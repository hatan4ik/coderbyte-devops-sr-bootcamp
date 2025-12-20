# FAANG Python Interview Guide (Python Basics)

This guide maps common Python interview prompts to the exercises in this folder.
Use it to practice problem framing, correctness, complexity, and production tradeoffs.

## How to use
1. Solve the baseline script without looking at the FAANG-grade version.
2. Compare your solution with the FAANG-grade version and note improvements.
3. Practice explaining complexity, edge cases, and test strategy out loud.

## Common questions mapped to exercises
| # | Topic | Baseline | FAANG-grade | Interview focus |
| --- | --- | --- | --- | --- |
| 1 | Log parsing and error counts | log_parser_01.py | log_parser_faang.py | regex parsing, streaming, counters, memory |
| 2 | Filter JSON records by key/value | json_filter_02.py | json_filter_faang.py | validation, type safety, input shapes |
| 3 | System health checks | system_health_03.py | system_health_faang.py | thresholds, metrics, exit codes |
| 4 | Word frequency and top-K | file_word_count_04.py | file_word_count_faang.py | hash maps, streaming, top-K |
| 5 | CSV analytics | csv_parser_05.py | csv_parser_faang.py | parsing, numeric stats, missing values |
| 6 | HTTP API client | api_client_06.py | api_client_faang.py | retries, timeouts, error handling |
| 7 | Process monitoring | process_monitor_07.py | process_monitor_faang.py | filtering, sorting, top-N |
| 8 | Log aggregation across files | log_aggregator_08.py | log_aggregator_faang.py | globbing, aggregation, memory |
| 9 | Web scraping | web_scraper_09.py | web_scraper_faang.py | validation, rate limiting, parsing |
| 10 | Concurrency fundamentals | concurrency_basics_10.py | concurrency_faang.py | async vs threads, I/O-bound work |
| 11 | Docker automation | docker_sdk_automation_11.py | docker_sdk_automation_faang.py | API design, failures, cleanup |
| 12 | INI config parsing | config_parser_ini_12.py | config_parser_ini_faang.py | validation, defaults, env overrides |

## Standard follow-ups to practice
- What are the time and space complexity of your approach?
- How does your solution behave with large inputs or streaming data?
- Which edge cases would you add tests for?
- What input validation is required to avoid crashes or bad output?
- What would you log or measure for production readiness?
- Where could you simplify the design without losing correctness?
