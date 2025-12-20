#!/usr/bin/env python3
"""FAANG-Grade INI Config Parser with Validation and Env Overrides"""

from __future__ import annotations

import configparser
import json
import os
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Optional
from urllib.parse import urlparse

import structlog

log = structlog.get_logger()


@dataclass(frozen=True)
class DatabaseConfig:
    host: str
    port: int
    name: str
    user: str
    password: Optional[str] = None

    def to_dict(self, redact: bool = True) -> dict:
        return {
            "host": self.host,
            "port": self.port,
            "name": self.name,
            "user": self.user,
            "password": "REDACTED" if redact and self.password else self.password,
        }


@dataclass(frozen=True)
class LoggingConfig:
    level: str
    file: Optional[str] = None
    max_size: Optional[str] = None

    def to_dict(self) -> dict:
        return {
            "level": self.level,
            "file": self.file,
            "max_size": self.max_size,
        }


@dataclass(frozen=True)
class APIConfig:
    base_url: str
    timeout: float
    retries: int

    def to_dict(self) -> dict:
        return {
            "base_url": self.base_url,
            "timeout": self.timeout,
            "retries": self.retries,
        }


@dataclass(frozen=True)
class AppConfig:
    database: DatabaseConfig
    logging: LoggingConfig
    api: APIConfig
    extras: dict[str, dict[str, str]]

    def to_dict(self, redact: bool = True) -> dict:
        return {
            "database": self.database.to_dict(redact=redact),
            "logging": self.logging.to_dict(),
            "api": self.api.to_dict(),
            "extras": self.extras,
        }


@dataclass(frozen=True)
class Result:
    value: Optional[AppConfig] = None
    errors: tuple[str, ...] = ()

    @property
    def is_ok(self) -> bool:
        return not self.errors

    @property
    def error_message(self) -> str:
        return "; ".join(self.errors)


@dataclass
class ConfigLoader:
    env_prefix: str = "APP"
    required_sections: tuple[str, ...] = ("database", "logging", "api")

    def load(self, file_path: Path) -> Result:
        if not file_path.exists():
            return Result(errors=(f"Config file not found: {file_path}",))

        parser = configparser.ConfigParser(interpolation=None)

        try:
            with file_path.open("r", encoding="utf-8") as handle:
                parser.read_file(handle)
        except (OSError, configparser.Error) as exc:
            return Result(errors=(f"Failed to read config: {exc}",))

        errors: list[str] = []
        overrides: list[str] = []

        for section in self.required_sections:
            if section not in parser:
                errors.append(f"Missing required section: [{section}]")

        if errors:
            return Result(errors=tuple(errors))

        database = self._parse_database(parser, overrides, errors)
        logging_config = self._parse_logging(parser, overrides, errors)
        api_config = self._parse_api(parser, overrides, errors)
        extras = self._collect_extras(parser)

        if errors:
            return Result(errors=tuple(errors))

        if overrides:
            log.info("env_overrides_applied", keys=overrides)

        return Result(
            value=AppConfig(
                database=database,
                logging=logging_config,
                api=api_config,
                extras=extras,
            )
        )

    def _env_key(self, section: str, key: str) -> str:
        return f"{self.env_prefix}_{section}_{key}".upper()

    def _get_value(
        self,
        parser: configparser.ConfigParser,
        section: str,
        key: str,
        overrides: list[str],
        default: Optional[str] = None,
    ) -> Optional[str]:
        env_key = self._env_key(section, key)
        if env_key in os.environ:
            overrides.append(env_key)
            return os.environ[env_key]
        if parser.has_option(section, key):
            return parser.get(section, key)
        return default

    def _require(self, value: Optional[str], section: str, key: str, errors: list[str]) -> None:
        if value is None or value == "":
            errors.append(f"Missing required key: [{section}] {key}")

    def _parse_int(
        self,
        value: Optional[str],
        section: str,
        key: str,
        errors: list[str],
        min_value: Optional[int] = None,
        max_value: Optional[int] = None,
    ) -> Optional[int]:
        if value is None:
            return None
        try:
            parsed = int(value)
        except ValueError:
            errors.append(f"Invalid integer for [{section}] {key}: {value}")
            return None
        if min_value is not None and parsed < min_value:
            errors.append(f"[{section}] {key} must be >= {min_value}")
            return None
        if max_value is not None and parsed > max_value:
            errors.append(f"[{section}] {key} must be <= {max_value}")
            return None
        return parsed

    def _parse_float(
        self,
        value: Optional[str],
        section: str,
        key: str,
        errors: list[str],
        min_value: Optional[float] = None,
    ) -> Optional[float]:
        if value is None:
            return None
        try:
            parsed = float(value)
        except ValueError:
            errors.append(f"Invalid float for [{section}] {key}: {value}")
            return None
        if min_value is not None and parsed < min_value:
            errors.append(f"[{section}] {key} must be >= {min_value}")
            return None
        return parsed

    def _parse_database(
        self,
        parser: configparser.ConfigParser,
        overrides: list[str],
        errors: list[str],
    ) -> DatabaseConfig:
        section = "database"
        host = self._get_value(parser, section, "host", overrides)
        name = self._get_value(parser, section, "name", overrides)
        user = self._get_value(parser, section, "user", overrides)
        password = self._get_value(parser, section, "password", overrides)
        port_raw = self._get_value(parser, section, "port", overrides, default="5432")

        self._require(host, section, "host", errors)
        self._require(name, section, "name", errors)
        self._require(user, section, "user", errors)

        port = self._parse_int(port_raw, section, "port", errors, min_value=1, max_value=65535) or 5432

        return DatabaseConfig(
            host=host or "",
            port=port,
            name=name or "",
            user=user or "",
            password=password,
        )

    def _parse_logging(
        self,
        parser: configparser.ConfigParser,
        overrides: list[str],
        errors: list[str],
    ) -> LoggingConfig:
        section = "logging"
        level = self._get_value(parser, section, "level", overrides, default="INFO")
        file_path = self._get_value(parser, section, "file", overrides)
        max_size = self._get_value(parser, section, "max_size", overrides)

        valid_levels = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}
        if level and level.upper() not in valid_levels:
            errors.append(f"[{section}] level must be one of {sorted(valid_levels)}")

        return LoggingConfig(level=(level or "INFO").upper(), file=file_path, max_size=max_size)

    def _parse_api(
        self,
        parser: configparser.ConfigParser,
        overrides: list[str],
        errors: list[str],
    ) -> APIConfig:
        section = "api"
        base_url = self._get_value(parser, section, "base_url", overrides)
        timeout_raw = self._get_value(parser, section, "timeout", overrides, default="10")
        retries_raw = self._get_value(parser, section, "retries", overrides, default="3")

        self._require(base_url, section, "base_url", errors)

        timeout = self._parse_float(timeout_raw, section, "timeout", errors, min_value=0.1) or 10.0
        retries = self._parse_int(retries_raw, section, "retries", errors, min_value=0) or 3

        if base_url:
            parsed = urlparse(base_url)
            if not parsed.scheme or not parsed.netloc:
                errors.append(f"[{section}] base_url must be a valid URL")

        return APIConfig(
            base_url=base_url or "",
            timeout=timeout,
            retries=retries,
        )

    def _collect_extras(self, parser: configparser.ConfigParser) -> dict[str, dict[str, str]]:
        extras: dict[str, dict[str, str]] = {}
        for section in parser.sections():
            if section in self.required_sections:
                continue
            extras[section] = dict(parser.items(section))
        return extras


def format_text(config: AppConfig, redact: bool = True) -> str:
    db = config.database.to_dict(redact=redact)
    lines = [
        "=== Config Summary ===",
        "",
        "[database]",
        f"host = {db['host']}",
        f"port = {db['port']}",
        f"name = {db['name']}",
        f"user = {db['user']}",
        f"password = {db['password']}",
        "",
        "[logging]",
        f"level = {config.logging.level}",
        f"file = {config.logging.file}",
        f"max_size = {config.logging.max_size}",
        "",
        "[api]",
        f"base_url = {config.api.base_url}",
        f"timeout = {config.api.timeout}",
        f"retries = {config.api.retries}",
    ]

    if config.extras:
        lines.append("")
        lines.append("[extras]")
        for section, values in sorted(config.extras.items()):
            lines.append(f"{section}: {values}")

    return "\n".join(lines)


def main(args: list[str]) -> int:
    if len(args) < 2:
        print("Usage: config_parser_ini_faang.py <config_file> [--json] [--validate-only] [--show-secrets]", file=sys.stderr)
        return 1

    file_path = Path(args[1])
    output_json = "--json" in args
    validate_only = "--validate-only" in args
    show_secrets = "--show-secrets" in args

    loader = ConfigLoader()
    result = loader.load(file_path)

    if not result.is_ok:
        log.error("config_validation_failed", errors=result.errors)
        print(json.dumps({"errors": list(result.errors)}, indent=2), file=sys.stderr)
        return 1

    log.info("config_loaded", file=str(file_path))

    if validate_only:
        print("Config valid")
        return 0

    if output_json:
        print(json.dumps(result.value.to_dict(redact=not show_secrets), indent=2))
    else:
        print(format_text(result.value, redact=not show_secrets))

    return 0


if __name__ == "__main__":
    structlog.configure(
        processors=[
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.JSONRenderer(),
        ]
    )
    sys.exit(main(sys.argv))
