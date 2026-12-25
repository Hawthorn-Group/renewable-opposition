# Headwind forward target: a new severe rule within 12 months

Built by `scripts/headwind_recurrence.py`. Internal. Every county-year in the frame (2977 counties (those with no undated severe rule)); the event is a severe rule dated in the test year, first or not. Each challenger is fit only on what was known before the test year.

Rule: forward_prior passes when its AUC beats both other challengers by 0.01 or more on at least 3 of 4 test years.

| Challenger | Test year | Counties | Events | Of them, repeat | AUC | Brier skill | ECE | Mean chance |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| resemblance | 2022 | 2977 | 78 | 9 | 0.7498 | -0.1976 | 0.0443 | 0.0705 |
| resemblance | 2023 | 2977 | 88 | 19 | 0.7476 | -0.3112 | 0.0643 | 0.0938 |
| resemblance | 2024 | 2977 | 89 | 24 | 0.7469 | -0.5026 | 0.087 | 0.1169 |
| resemblance | 2025 | 2977 | 78 | 35 | 0.7489 | -0.9338 | 0.1126 | 0.1388 |
| forward_pool | 2022 | 2977 | 78 | 9 | 0.7515 | 0.0083 | 0.0123 | 0.0154 |
| forward_pool | 2023 | 2977 | 88 | 19 | 0.7376 | -0.0001 | 0.0061 | 0.0277 |
| forward_pool | 2024 | 2977 | 89 | 24 | 0.7356 | 0.0046 | 0.0054 | 0.0353 |
| forward_pool | 2025 | 2977 | 78 | 35 | 0.7631 | -0.0066 | 0.0108 | 0.037 |
| forward_prior | 2022 | 2977 | 78 | 9 | 0.7373 | -0.001 | 0.0124 | 0.016 |
| forward_prior | 2023 | 2977 | 88 | 19 | 0.7277 | 0.0017 | 0.0074 | 0.0283 |
| forward_prior | 2024 | 2977 | 89 | 24 | 0.7363 | 0.0116 | 0.006 | 0.0359 |
| forward_prior | 2025 | 2977 | 78 | 35 | 0.7797 | 0.0043 | 0.0114 | 0.0376 |

| Challenger | Median AUC | Median Brier skill |
|---|---:|---:|
| resemblance | 0.7483 | -0.4069 |
| forward_pool | 0.7446 | 0.0022 |
| forward_prior | 0.7368 | 0.003 |

forward_prior beats resemblance on 1 test year(s) and forward_pool on 1. Passes: no.
