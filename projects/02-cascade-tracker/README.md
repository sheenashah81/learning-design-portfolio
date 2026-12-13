# Project 02: Teacher-training cascade tracker & QA dashboard

**Status:** prototype. **All data is synthetic** and describes no real programme.

## Problem
Training passed down in layers (Master Trainers → Trainers → Teachers) can lose people and quality at each step. A programme manager needs to see where, and act.

## What's here
| Path | What it is |
|---|---|
| `dashboard/index.html` | The dashboard. Download the repo and open this file in a browser |
| `data/` | Synthetic data and the script that generates it |
| [`../../docs/blueprint/02-cascade-tracker.md`](../../docs/blueprint/02-cascade-tracker.md) | What was built, why and how |

## What the dashboard shows
Reach against target, observation quality by level and region, timeliness, and which region to support first.

## Limitations
- Invented data with patterns built in on purpose. It demonstrates a method, not a result.
- Attendance is counted per session, so individuals cannot be followed between levels.
- Flag thresholds are example choices, not standards.
- The observation checklist was designed for classroom lessons and is reused here for training sessions.
- Built with AI assistance.
