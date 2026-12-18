# Headwind forward target: a new severe rule within 12 months

Built by `scripts/headwind_recurrence.py`. Internal. Every county-year in the frame (2974 counties (those with no undated severe rule)); the event is a severe rule dated in the test year, first or not. Each challenger is fit only on what was known before the test year.

Rule: forward_prior passes when its AUC beats both other challengers by 0.01 or more on at least 3 of 4 test years.

| Challenger | Test year | Counties | Events | Of them, repeat | AUC | Brier skill | ECE | Mean chance |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| resemblance | 2022 | 2974 | 78 | 9 | 0.75 | -0.1873 | 0.0437 | 0.0699 |
| resemblance | 2023 | 2974 | 87 | 18 | 0.7449 | -0.3132 | 0.0639 | 0.0932 |
| resemblance | 2024 | 2974 | 91 | 25 | 0.7479 | -0.4724 | 0.0858 | 0.1164 |
| resemblance | 2025 | 2974 | 79 | 35 | 0.7512 | -0.8989 | 0.1119 | 0.1385 |
| forward_pool | 2022 | 2974 | 78 | 9 | 0.7512 | 0.0103 | 0.0117 | 0.0154 |
| forward_pool | 2023 | 2974 | 87 | 18 | 0.7341 | -0.0027 | 0.0056 | 0.0282 |
| forward_pool | 2024 | 2974 | 91 | 25 | 0.7355 | 0.0074 | 0.0045 | 0.0351 |
| forward_pool | 2025 | 2974 | 79 | 35 | 0.7652 | -0.0028 | 0.0107 | 0.0373 |
| forward_prior | 2022 | 2974 | 78 | 9 | 0.7369 | 0.0018 | 0.0121 | 0.016 |
| forward_prior | 2023 | 2974 | 87 | 18 | 0.7246 | -0.0013 | 0.0069 | 0.0287 |
| forward_prior | 2024 | 2974 | 91 | 25 | 0.7376 | 0.0183 | 0.0056 | 0.0359 |
| forward_prior | 2025 | 2974 | 79 | 35 | 0.7785 | 0.0057 | 0.0113 | 0.0379 |

| Challenger | Median AUC | Median Brier skill |
|---|---:|---:|
| resemblance | 0.749 | -0.3928 |
| forward_pool | 0.7433 | 0.0024 |
| forward_prior | 0.7372 | 0.0037 |

forward_prior beats resemblance on 1 test year(s) and forward_pool on 1. Passes: no.
