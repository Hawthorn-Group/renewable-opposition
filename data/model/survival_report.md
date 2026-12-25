# Time to decision: survival model (internal)

Registration: `config/survival_registration.json` (2026-12-09). Script: `scripts/survival_model.py`. The design is data-centers' `survival_model.py`.

Frame: 69 contested projects with an announcement date. 64 reached a confirmed decision (27 blocked, 37 advanced). 5 are censored: still pending or not confirmed, counted from the announcement to their last known activity.

Left out: 437 with no announcement date, 5 decided with no usable decision date, and 88 with no activity after the announcement.

## How long a decision takes

Median time from announcement to a confirmed decision (Kaplan-Meier): 2300 days (about 76 months). The 90% interval of the median runs from 2049 days (about 67 months) to 2647 days (about 87 months). Without the censored projects the median would be 2278 days (about 75 months), which leaves out every project still waiting.

Among confirmed decisions only: median 2165 days (about 71 months) for blocked projects and 2468 days (about 81 months) for advanced ones. Log-rank chi-square 0.076, p = 0.783.

## Cox model

Hazard ratios per standard deviation of each input, with 90% intervals. Above 1 means a quicker confirmed decision, in either direction.

| Input | Hazard ratio | 90% interval |
|---|---:|---|
| tech_wind | 0.786 | 0.616 to 1.004 |
| tech_storage | 1.089 | 0.831 to 1.428 |
| log_queue_capacity_mw | 1.02 | 0.832 to 1.251 |
| log_pop_density | 0.8 | 0.606 to 1.057 |

Cross-validated concordance: 0.5 (0.5 is chance).

## Reading

A hazard ratio above 1 means projects with that input reached a confirmed decision sooner, in either direction. It describes an association in this record, never a cause, and says nothing about whether a project was blocked.

The frame is small, and the record of decisions grows as the daily routine reads documents. A month date carries up to 30 days of error.
