# Python Basics Exercises

This directory contains 12 Python exercises covering essential DevOps automation tasks.
It also includes FAANG-grade variants designed to mirror common interview follow-ups
(scalability, validation, observability, and production-grade error handling).

See `FAANG_INTERVIEW_GUIDE.md` for the most common questions mapped to each exercise.

## Exercises

1. **log_parser_01.py** - Parse log files and extract error patterns
   ```bash
   python log_parser_01.py /var/log/syslog
   ```

2. **json_filter_02.py** - Filter JSON data based on criteria
   ```bash
   python json_filter_02.py data.json [key] [value]
   ```

3. **system_health_03.py** - Monitor CPU, memory, and disk usage
   ```bash
   python system_health_03.py
   ```

4. **file_word_count_04.py** - Count words and find most frequent words
   ```bash
   python file_word_count_04.py document.txt
   ```

5. **csv_parser_05.py** - Parse and analyze CSV data
   ```bash
   python csv_parser_05.py data.csv
   ```

6. **api_client_06.py** - Make HTTP requests and handle responses
   ```bash
   python api_client_06.py https://api.example.com/data [GET|POST] [json_data]
   ```

7. **process_monitor_07.py** - Monitor running processes
   ```bash
   python process_monitor_07.py [process_name]
   ```

8. **log_aggregator_08.py** - Aggregate logs from multiple files
   ```bash
   python log_aggregator_08.py "/var/log/*.log"
   ```

9. **web_scraper_09.py** - Simple web scraping with requests
   ```bash
   python web_scraper_09.py https://example.com
   ```

10. **concurrency_basics_10.py** - Threading and multiprocessing examples
    ```bash
    python concurrency_basics_10.py
    ```

11. **docker_sdk_automation_11.py** - Manage Docker containers with Python
    ```bash
    python docker_sdk_automation_11.py list
    python docker_sdk_automation_11.py stats container_name
    ```

12. **config_parser_ini_12.py** - Parse INI configuration files
    ```bash
    python config_parser_ini_12.py config.ini
    ```

## FAANG Interview Track (Production-Grade Variants)

1. **log_parser_faang.py** - Streaming parser, typed entries, structured logging
2. **json_filter_faang.py** - Type-safe filtering with validation and result objects
3. **system_health_faang.py** - Metrics, thresholds, alerts, and multiple outputs
4. **file_word_count_faang.py** - Streaming word counts with summary stats
5. **csv_parser_faang.py** - Streaming CSV analysis with numeric stats
6. **api_client_faang.py** - Async client with retry, circuit breaker, and logging
7. **process_monitor_faang.py** - Metrics, typed process info, JSON output
8. **log_aggregator_faang.py** - Streaming aggregation with structured results
9. **web_scraper_faang.py** - Async scraper with rate limiting and validation
10. **concurrency_faang.py** - Async concurrency patterns with telemetry
11. **docker_sdk_automation_faang.py** - Hardened Docker automation
12. **config_parser_ini_faang.py** - Validated config parsing with env overrides

## Prerequisites

Install required packages:
```bash
pip install -r requirements.txt
```

If you only need the baseline scripts:
```bash
pip install psutil requests docker beautifulsoup4
```

## Learning Path

1. Start with basic file operations (1, 4, 5, 12)
2. Move to system monitoring (3, 7)
3. Practice API and web interactions (6, 9)
4. Learn concurrency concepts (10)
5. Explore Docker automation (11)

Each script includes error handling and can be run independently. For interview prep,
implement the baseline version first, then walk through the FAANG-grade variant and
be ready to explain tradeoffs (complexity, memory, correctness, and observability).
