# Cost of a siting slip: solar, wind and storage

Generated December 30, 2026 by `scripts/cost_cfo.py`. **Internal, not for client delivery.** No
decision has been made about quoting these figures outside the company. (Price decided on
October 27, 2026 how the data center rate card may be quoted.) Until Price decides for this brief,
every section stays internal.

These are unit costs from published figures and Hawthorn's stated assumptions, for a project whose
schedule slips, whatever the reason; a slip is a delay to the schedule, measured in months. Each input is an
anchor (a low-high value in `config/cost_anchors.json`). The figures do not measure what opposition
does to a project, and no probability of a slip or a block is multiplied into them. Every cost
figure is a low-high range, except in the sensitivity tables, which hold the other anchors at their
midpoints. Apply your own slip scenario to your own site.

## One month of slip, per MW (national rates)

National rates means every anchor is a national figure; none is regional yet. Delay cost is construction
escalation plus the economic cost of deferring the project's net gain (the present value of gross
revenue less fixed operation and maintenance (O&M) cost, less the cost to build it). Both are
discounted at the cost of capital (the annual rate used to discount future dollars). A project whose
revenue does not recover its build cost on these figures carries escalation only, so the deferral
range can start at $0. The two parts are ranged together, so the delay cost is not the sum of their
ends. Capital at risk (development spending before construction, estimated as
an assumed 2.6% to 6.8% of installed cost) is what a blocked project would not recover.

| Technology | Delay cost per MW per month | of which escalation | of which deferral | Capital at risk per MW if blocked |
|---|---|---|---|---|
| Solar PV | $2K to $4K | $2K to $3K | $0 to $1K | $44K to $120K |
| Land-based wind | $0 to $7K | $0 to $3K | $0 to $4K | $44K to $131K |
| Battery storage | $3K to $19K | $0 to $5K | $3K to $16K | $28K to $99K |

Gross revenue deferred, for comparison only (revenue that arrives later, not a cost, and never added to the delay cost): solar PV $6K to $12K per MW per month; land-based wind $6K to $19K per MW per month; battery storage $22K to $31K per MW per month.

## A 100 MW project, national rates

**Solar PV**

| Slip | Escalation | Deferral | Delay cost |
|---|---|---|---|
| 3 months | $699K to $867K | $0 to $381K | $699K to $1.2M |
| 6 months | $1.4M to $1.7M | $0 to $757K | $1.4M to $2.4M |
| 12 months | $2.6M to $3.4M | $0 to $1.5M | $2.6M to $4.7M |
| 18 months | $3.8M to $4.9M | $0 to $2.2M | $3.8M to $6.9M |
| 24 months | $4.9M to $6.4M | $0 to $2.9M | $4.9M to $9.0M |

**Land-based wind**

| Slip | Escalation | Deferral | Delay cost |
|---|---|---|---|
| 3 months | $0 to $940K | $0 to $1.3M | $0 to $2.2M |
| 6 months | $0 to $1.9M | $0 to $2.6M | $0 to $4.3M |
| 12 months | $0 to $3.6M | $0 to $5.2M | $0 to $8.4M |
| 18 months | $0 to $5.3M | $0 to $7.7M | $0 to $12.4M |
| 24 months | $0 to $7.0M | $0 to $10.1M | $0 to $16.3M |

**Battery storage**

| Slip | Escalation | Deferral | Delay cost |
|---|---|---|---|
| 3 months | $0 to $1.4M | $891K to $4.6M | $891K to $5.7M |
| 6 months | $0 to $2.8M | $1.8M to $9.2M | $1.8M to $11.2M |
| 12 months | $0 to $5.5M | $3.5M to $18.0M | $3.5M to $22.0M |
| 18 months | $0 to $8.2M | $5.1M to $26.5M | $5.1M to $32.3M |
| 24 months | $0 to $10.7M | $6.6M to $34.6M | $6.6M to $42.2M |

Every component scales with MW; `data/cost/cost_scenarios.csv` has each technology.

## Federal tax credit deadlines

The clean electricity credits change at a date rather than by the month. Each deadline
changes what a project can claim: see the Rule column. Whether a given project qualifies is a
tax question for the project's own counsel.

| Applies to | Rule | Date | Source |
|---|---|---|---|
| solar PV, land-based wind | Construction must begin by this date for the 2027 placed-in-service cutoff not to apply (Public Law 119-21 sections 70512 and 70513; IRS Notice 2025-42: the physical work test is the only method, and the 5% safe harbor is kept only for solar of 1.5 MW AC or less). | 2026-07-04 (passed) | https://www.irs.gov/pub/irs-drop/n-25-42.pdf |
| solar PV, land-based wind | A wind or solar facility whose construction begins after 2026-07-04 gets no 45Y or 48E credit if placed in service after this date | 2027-12-31 | https://www.govinfo.gov/content/pkg/PLAW-119publ21/pdf/PLAW-119publ21.pdf |
| solar PV, land-based wind | A facility whose construction began by 2026-07-04 keeps the continuity safe harbor if placed in service no more than four calendar years after the year construction began (end of 2030 for construction begun in 2026) | 2030-12-31 | https://www.irs.gov/pub/irs-drop/n-25-42.pdf |
| battery storage | Energy storage is exempt from the 2027 cutoff; its credit is the full credit for construction beginning by the end of 2033, 75% in 2034, 50% in 2035 and none after (applicable year 2032) | 2034-01-01 | https://www.govinfo.gov/content/pkg/PLAW-119publ21/pdf/PLAW-119publ21.pdf |

The table below (also in `data/cost/cost_rate_card.csv`) is the 48E credit at 30% (prevailing wage and apprenticeship requirements met) times the full per-MW capital cost: an upper bound on the credit at stake at the December 31, 2027 placed-in-service date.

| Technology | Credit at stake per MW |
|---|---|
| Solar PV | $507K to $531K |
| Land-based wind | $510K to $576K |

## Which anchor moves the delay cost most

A 100 MW project slipping 12 months, national rates, every anchor at its midpoint except the one moved from its low to its high value. Largest swing first.

**Solar PV**

| Anchor | Confidence | At its low | At its high | Swing |
|---|---|---|---|---|
| `construction_escalation_solar` | published | $2.7M | $3.2M | $484K |
| `capex_per_mw_solar` | published | $2.9M | $3.1M | $138K |
| `carrying_rate` | assumption | $3.0M | $2.9M | $95K |
| `capacity_factor_solar` | published | $3.0M | $3.0M | $0 |
| `fixed_om_kw_year_solar` | published | $3.0M | $3.0M | $0 |
| `ppa_price_mwh_solar` | published | $3.0M | $3.0M | $0 |
| `project_life_years_solar` | published | $3.0M | $3.0M | $0 |

**Land-based wind**

| Anchor | Confidence | At its low | At its high | Swing |
|---|---|---|---|---|
| `construction_escalation_wind` | assumption | $0 | $3.4M | $3.4M |
| `ppa_price_mwh_wind` | published | $1.7M | $3.5M | $1.8M |
| `capex_per_mw_wind` | published | $1.6M | $1.8M | $205K |
| `carrying_rate` | assumption | $1.7M | $1.7M | $53K |
| `capacity_factor_wind` | published | $1.7M | $1.7M | $0 |
| `fixed_om_kw_year_wind` | published | $1.7M | $1.7M | $0 |
| `project_life_years_wind` | published | $1.7M | $1.7M | $0 |

**Battery storage**

| Anchor | Confidence | At its low | At its high | Swing |
|---|---|---|---|---|
| `capacity_price_kw_month_battery_storage` | assumption | $9.6M | $16.8M | $7.1M |
| `construction_escalation_battery_storage` | assumption | $10.8M | $15.6M | $4.7M |
| `project_life_years_battery_storage` | published | $11.7M | $14.5M | $2.8M |
| `capex_per_mw_battery_storage` | published | $14.1M | $12.3M | $1.9M |
| `fixed_om_kw_year_battery_storage` | published | $13.7M | $12.7M | $1.1M |
| `carrying_rate` | assumption | $12.8M | $12.9M | $78K |

## How long these spans have run (observed, descriptive)

From `data/cost/cost_ledger.csv`: the recorded span from a contested project's start date (its
first interconnection request, or a dated event in the record) to its decision, for the priced
rows with a confirmed outcome. These
are the tracked sample's own histories, not a forecast and not an effect of opposition; most
contested projects have no dated first request and are not in it.

| Technology | Projects | First quartile | Median | Third quartile |
|---|---|---|---|---|
| Solar PV | 33 | 4.5 years | 5.8 years | 6.9 years |
| Land-based wind | 34 | 4.2 years | 6.1 years | 9.4 years |
| Battery storage | 7 (few projects) | 3.2 years | 3.8 years | 5.3 years |

## Assumptions and sources

| Anchor | Low | High | Unit | Confidence | As of | Re-verify by |
|---|---|---|---|---|---|---|
| `capacity_factor_solar` | 0.23 | 0.25 | fraction | published | 2026-10 | 2027-10-31 |
| `capacity_factor_wind` | 0.335 | 0.382 | fraction | published | 2024-08 | 2026-12-31 |
| `capacity_price_kw_month_battery_storage` | 22 | 31 | USD per kW-month | assumption | 2026-07 | 2027-01-31 |
| `capex_per_mw_battery_storage` | 1,080,000 | 1,460,000 | USD per MW (4-hour) | published | 2026-07 | 2027-07-31 |
| `capex_per_mw_solar` | 1,690,000 | 1,770,000 | USD per MW (AC) | published | 2026-10 | 2027-10-31 |
| `capex_per_mw_wind` | 1,700,000 | 1,920,000 | USD per MW | published | 2024-08 | 2026-12-31 |
| `carrying_rate` | 0.056 | 0.09 | fraction per year (nominal) | assumption | 2026-08 | 2027-02-28 |
| `construction_escalation_battery_storage` | 0 | 0.04 | fraction per year (real) | assumption | 2026-10 | 2027-04-30 |
| `construction_escalation_solar` | 0.017 | 0.02 | fraction per year (real) | published | 2026-10 | 2027-10-31 |
| `construction_escalation_wind` | 0 | 0.02 | fraction per year (real) | assumption | 2024-08 | 2026-12-31 |
| `credit_rate` | 0.3 | 0.3 | fraction of capital cost | published | 2025-07 | 2027-05-31 |
| `fixed_om_kw_year_battery_storage` | 15 | 31 | USD per kW per year | published | 2026-07 | 2027-07-31 |
| `fixed_om_kw_year_solar` | 11 | 24.66 | USD per kW (AC) per year | published | 2026-10 | 2027-10-31 |
| `fixed_om_kw_year_wind` | 41.9 | 43 | USD per kW per year | published | 2026-08 | 2027-08-31 |
| `ppa_price_mwh_solar` | 34 | 64.23 | USD per MWh | published | 2026-10 | 2027-01-31 |
| `ppa_price_mwh_wind` | 25 | 68.27 | USD per MWh | published | 2026-10 | 2027-01-31 |
| `predevelopment_share` | 0.026 | 0.068 | fraction of capital cost | assumption | 2025-12 | 2026-12-31 |
| `project_life_years_battery_storage` | 15 | 20 | years | published | 2026-08 | 2027-07-31 |
| `project_life_years_solar` | 30 | 35 | years | published | 2026-10 | 2027-10-31 |
| `project_life_years_wind` | 30 | 30 | years | published | 2026-08 | 2027-08-31 |

Hawthorn's assumptions, not published figures, each with its basis in the methodology: `capacity_price_kw_month_battery_storage`, `carrying_rate`, `construction_escalation_battery_storage`, `construction_escalation_wind`, `predevelopment_share`. Sources and what each figure includes: `data/cost/cost_methodology.md`.

No anchor was past its re-verify date on December 30, 2026. The next one due is `capex_per_mw_wind`, on December 31, 2026.

## Applying these to a site

1. Pick the technology and the site's MW. Multiply the per-MW figures by the MW.
2. Choose the slip you want to price (months) and multiply the per-month delay cost by it; for a
   long slip, read `data/cost/cost_scenarios.csv` instead: escalation compounds and later dollars are
   discounted, so months times the monthly figure is only close.
3. If the site could be blocked, the development capital at risk is the per-MW figure times the MW.
4. For solar and wind, check the slip against the tax credit deadlines above: a slip that crosses
   one puts the credit at stake, whatever its length.
5. Keep gross revenue deferred out of any total.
