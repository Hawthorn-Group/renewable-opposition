# Time to decision: survival model (internal)

Registration: `config/survival_registration.json` (2026-12-09). Script: `scripts/survival_model.py`. The design is data-centers' `survival_model.py`.

Frame: 91 contested projects with an announcement date. 86 reached a confirmed decision (40 blocked, 46 advanced). 5 are censored: still pending or not confirmed, counted from the announcement to their last known activity.

Left out: 455 with no announcement date, 9 decided with no usable decision date, and 44 with no activity after the announcement.

## How long a decision takes

Median time from announcement to a confirmed decision (Kaplan-Meier): 2174 days (about 71 months). The 90% interval of the median runs from 1919 days (about 63 months) to 2412 days (about 79 months). Without the censored projects the median would be 2077 days (about 68 months), which leaves out every project still waiting.

Among confirmed decisions only: median 1971 days (about 65 months) for blocked projects and 2228 days (about 73 months) for advanced ones. Log-rank chi-square 0.546, p = 0.4599.

## Cox model

Hazard ratios per standard deviation of each input, with 90% intervals. Above 1 means a quicker confirmed decision, in either direction.

| Input | Hazard ratio | 90% interval |
|---|---:|---|
| tech_wind | 0.876 | 0.716 to 1.072 |
| tech_storage | 1.031 | 0.848 to 1.254 |
| log_queue_capacity_mw | 0.983 | 0.818 to 1.183 |
| log_pop_density | 0.93 | 0.75 to 1.154 |

Cross-validated concordance: 0.442 (0.5 is chance).

## Reading

A hazard ratio above 1 means projects with that input reached a confirmed decision sooner, in either direction. It describes an association in this record, never a cause, and says nothing about whether a project was blocked.

The frame is small, and the record of decisions grows as the daily routine reads documents. A month date carries up to 30 days of error.
