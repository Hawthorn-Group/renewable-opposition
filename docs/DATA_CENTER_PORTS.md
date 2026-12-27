# Bringing data-centers changes into renewables

Hawthorn's data center platform is older than this tracker and changes every
day. Many of its changes would help here too. On 2026-12-27 Price asked for
three agents that keep bringing them over, each with one job.

| Step | Agent | What it does | What it leaves behind |
|---|---|---|---|
| Find | `dc-change-scanner` | reads what merged in data-centers since the last scan, and checks whether renewables already has it | proposed items for the ledger |
| Translate | `dc-change-translator` | takes one item and works out what each data center rule becomes for solar, wind and battery storage, with a trial on our own records | a build brief |
| Build | `dc-change-integrator` | builds that brief by this repository's own paths, with tests | a change ready for review, and the item marked ported |

`/port-data-centers` runs them in that order. The session that runs it commits,
reviews and opens the pull request.

## When it runs

It runs in Part B of the Tuesday "Renewables scout: build approved picks"
scheduled task, which builds at most one item a week. Price chose that on
2026-12-11 instead of a separate task. Any session can also run
`/port-data-centers` when he asks.

## The ledger

`config/data_center_ports.json` remembers what earlier runs decided. It holds
the data-centers commit the last scan read up to, and one item per change that
looked useful. A run starts from that commit, so a missed week is caught up and
nothing is weighed twice.

```bash
python scripts/dc_ports.py changes --dc ../data-centers   # what is new
python scripts/dc_ports.py formats --dc ../data-centers   # shared files still equal?
python scripts/dc_ports.py next                           # what to build next
python scripts/dc_ports.py check                          # is the ledger well formed?
```

| Status | Meaning |
|---|---|
| `queued` | Renewables should have it, and nothing is built yet. |
| `ported` | Built here. `ported_in` names the pull request. |
| `covered` | This repository already did it another way. |
| `shared_first` | It touches a file both repositories hold byte for byte. It changes in data-centers first, and then this repository moves its pin. |
| `needs_price` | It waits on a decision only Price can make. |
| `not_ported` | Looked at and left out. The reason is recorded. |

Priority 1 repairs a fault here or serves goals R1 to R3 (documents read,
counties examined, project dates and the project universe). Priority 2 adds a count of
local opposition, a source or a model method. Priority 3 is the rest.

## Rules

- An idea is ported and a module is never copied. The exceptions are the
  pinned files listed under `shared_files` in the ledger.
- A result does not carry over. A method that worked for data centers is
  tested again on renewables records.
- What data-centers keeps internal stays out. This repository is public, and it
  names no client.
- Open-source tools and paper methods take the other path, through
  `renewables-integrator` (`docs/SCOUT_BUILDS.md`).
