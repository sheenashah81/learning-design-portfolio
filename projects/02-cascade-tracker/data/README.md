# Data guide (all synthetic)

Regions, people and scores are **invented**. Patterns were built in on purpose so a dashboard has something to show. They are not evidence about any real programme.

## Files

| File | Rows | What it is |
|---|---|---|
| `generate_data.py` | n/a | The script that makes the other three. Fixed random seed, so it gives the same data every run. |
| `regions.csv` | 4 | Fictional regions and training targets per level |
| `trainings.csv` | 80 | One row per training session: level, region, planned vs held date, planned vs present attendees |
| `observations.csv` | 75 | One row per observed session: 8 checklist indicators (0/1), total score and score % |

## How the three tables connect

```
regions.csv ──(region_id)──► trainings.csv ──(session_id)──► observations.csv
```

The 8 indicators in `observations.csv` are the **observation checklist from Project 01** (`assessment-tools.md`, tool C). That is the link between the two projects.

## Built-in story (what the dashboard should surface)

| Pattern | Result in the data |
|---|---|
| Attendance falls down the cascade | Master Trainer 96% → Trainer 88% → Teacher 81% |
| Quality falls down the cascade ("dilution") | Observation score 91% → 79% → 63% |
| One region is weaker | Coastal Belt scores about 49% at teacher level against 65–70% elsewhere |
| One region runs later | Coastal Belt about 10 days late on average against 4–6 elsewhere |
| Sessions not held | 2, both in Coastal Belt |

*Not claimed:* which individual checklist indicator is weakest. The sample is too small and the result is noisy.

## Re-generate

```
python3 generate_data.py
```
