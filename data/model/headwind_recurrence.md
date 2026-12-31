# Headwind forward target: a new severe rule within 12 months

Built by `scripts/headwind_recurrence.py`. Internal. Every county-year in the frame (2977 counties (those with no undated severe rule)); the event is a severe rule dated in the test year, first or not. Each challenger is fit only on what was known before the test year.

Rule: forward_prior passes when its AUC beats both other challengers by 0.01 or more on at least 3 of 4 test years.

| Challenger | Test year | Counties | Events | Of them, repeat | AUC | Brier skill | ECE | Mean chance |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| resemblance | 2022 | 2977 | 74 | 10 | 0.7441 | -0.2114 | 0.0417 | 0.0665 |
| resemblance | 2023 | 2977 | 84 | 18 | 0.747 | -0.3019 | 0.0599 | 0.0881 |
| resemblance | 2024 | 2977 | 82 | 20 | 0.7358 | -0.547 | 0.0826 | 0.1102 |
| resemblance | 2025 | 2977 | 75 | 36 | 0.7615 | -0.8621 | 0.1058 | 0.131 |
| forward_pool | 2022 | 2977 | 74 | 10 | 0.7461 | 0.0054 | 0.012 | 0.0141 |
| forward_pool | 2023 | 2977 | 84 | 18 | 0.7422 | -0.006 | 0.0069 | 0.0264 |
| forward_pool | 2024 | 2977 | 82 | 20 | 0.728 | -0.0146 | 0.0066 | 0.0341 |
| forward_pool | 2025 | 2977 | 75 | 36 | 0.7708 | 0.0036 | 0.0097 | 0.0349 |
| forward_prior | 2022 | 2977 | 74 | 10 | 0.7443 | -0.0053 | 0.0124 | 0.015 |
| forward_prior | 2023 | 2977 | 84 | 18 | 0.7336 | -0.0106 | 0.0091 | 0.0271 |
| forward_prior | 2024 | 2977 | 82 | 20 | 0.73 | -0.0195 | 0.0073 | 0.0348 |
| forward_prior | 2025 | 2977 | 75 | 36 | 0.7886 | 0.0165 | 0.0104 | 0.0356 |

| Challenger | Median AUC | Median Brier skill |
|---|---:|---:|
| resemblance | 0.7455 | -0.4244 |
| forward_pool | 0.7441 | -0.0012 |
| forward_prior | 0.7389 | -0.008 |

forward_prior beats resemblance on 1 test year(s) and forward_pool on 1. Passes: no.
