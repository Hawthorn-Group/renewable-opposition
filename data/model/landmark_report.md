# Landmark model (internal)

An early warning for pending projects: given a project still undecided W days after it was announced, how often were projects like it blocked. Registration: `config/landmark_registration.json` (registered 2026-12-08), carried over from data-centers' landmark model.

## Frame counts by window

| Window (days) | Projects | Blocked | Not blocked | Feasible |
|---|---|---|---|---|
| 30 | 240 | 133 | 107 | yes |
| 60 | 232 | 126 | 106 | yes |
| 90 | 226 | 122 | 104 | yes |
| 120 | 221 | 120 | 101 | yes |
| 180 | 212 | 114 | 98 | yes |

A window is feasible with at least 40 projects and 12 in each arm.

No feasible window beat the base-rate Brier score, so no model is selected.

- `data/review/decision_date_worklist.csv`: 4 decided project(s) with an announcement date but no day-precision decision date (1 blocked).
- `data/review/announce_date_worklist.csv`: 84 decided project(s) with a decision date but no dated interconnection request.

Nothing here is a forecast for a named project, says anything about cause, reaches a page or a client, or is multiplied into a cost.
