"""
Generate SYNTHETIC data for the cascade tracker (Project 02).

Nothing here is real. Regions, numbers and scores are invented.
Patterns are built in on purpose so the dashboard has a story to show. The parameters
below were chosen to make these patterns clear; the data illustrates a dashboard, it is not evidence of anything real:
  1. Attendance falls at each level down the cascade.
  2. Observation quality falls at each level ("dilution").
  3. One region (Coastal Belt) is weaker and runs later than the rest.
  4. At the teacher level, "retrieval starter" and "learners explain why"
     get an extra penalty (the hardest practices to keep). With only ~55
     teacher-level observations this is noisy, so the indicator ranking in the
     output is NOT a clean story and the dashboard should not over-claim it.

Run:  python3 generate_data.py     (standard library only; fixed seed = reproducible)
"""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)
OUT = Path(__file__).parent

# ---- Regions (fictional) -------------------------------------------------
# att_mod / quality_mod shift attendance and observation scores; delay_mod adds days late.
REGIONS = [
    # id, name, att_mod, quality_mod, delay_mod
    ("R1", "Northern Plains", 0.00, 0.00, 0),
    ("R2", "Lake Basin", 0.02, 0.03, 0),
    ("R3", "Coastal Belt", -0.08, -0.18, 6),   # the weaker region
    ("R4", "Central Highlands", 0.03, 0.04, -1),
]

# Targets per region: how many people the programme aims to train at each level.
TARGETS = {1: 6, 2: 20, 3: 300}
LEVEL_NAMES = {1: "Master Trainer", 2: "Trainer", 3: "Teacher"}

# Sessions per region, and planned attendees per session (matches the targets above).
SESSIONS = {1: (1, 6), 2: (4, 5), 3: (15, 20)}

BASE_ATTENDANCE = {1: 0.97, 2: 0.90, 3: 0.82}
BASE_QUALITY = {1: 0.94, 2: 0.84, 3: 0.70}
MEAN_DELAY_DAYS = {1: 1, 2: 3, 3: 6}
OBSERVED_SHARE = {1: 1.0, 2: 1.0, 3: 0.85}

# The 8 indicators are the observation checklist from Project 01 (assessment-tools.md, tool C).
INDICATORS = [
    "ind1_attempt_before_explain",
    "ind2_retrieval_starter",
    "ind3_one_core_idea",
    "ind4_learners_explain_why",
    "ind5_most_learners_involved",
    "ind6_checks_understanding",
    "ind7_keeps_non_negotiables",
    "ind8_exit_ticket",
]
# Extra drop at teacher level for the hardest-to-keep practices.
LEVEL3_PENALTY = {"ind2_retrieval_starter": 0.15, "ind4_learners_explain_why": 0.10}

START = {1: date(2026, 2, 9), 2: date(2026, 3, 9), 3: date(2026, 5, 4)}
GAP_DAYS = {1: 0, 2: 14, 3: 7}


def clamp(x, lo, hi):
    return max(lo, min(hi, x))


def main():
    with open(OUT / "regions.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["region_id", "region_name", "target_master_trainers",
                    "target_trainers", "target_teachers"])
        for rid, name, *_ in REGIONS:
            w.writerow([rid, name, TARGETS[1], TARGETS[2], TARGETS[3]])

    trainings, observations = [], []
    sid = obs_n = 0

    for ri, (rid, rname, att_mod, q_mod, delay_mod) in enumerate(REGIONS):
        for level in (1, 2, 3):
            n_sessions, planned_n = SESSIONS[level]
            for i in range(n_sessions):
                sid += 1
                session_id = f"T{sid:03d}"
                planned = START[level] + timedelta(days=GAP_DAYS[level] * i + 2 * ri)
                delay = max(0, round(random.gauss(MEAN_DELAY_DAYS[level] + delay_mod, 2)))
                # In the weakest region, two teacher sessions never happen (fixed, so the story is stable).
                held = not (level == 3 and rid == "R3" and i in (4, 11))
                if held:
                    rate = clamp(BASE_ATTENDANCE[level] + att_mod, 0.3, 1.0)
                    # Expected attendance plus small noise (less random than a coin-flip per person).
                    present = round(planned_n * rate + random.gauss(0, 0.6))
                    present = int(clamp(present, 1, planned_n))
                    held_date = (planned + timedelta(days=delay)).isoformat()
                else:
                    present, held_date = 0, ""
                trainings.append({
                    "session_id": session_id, "level": level,
                    "level_name": LEVEL_NAMES[level], "region_id": rid,
                    "planned_date": planned.isoformat(), "held_date": held_date,
                    "days_late": delay if held else "",
                    "status": "held" if held else "not_held",
                    "planned_attendees": planned_n, "present_attendees": present,
                })
                if held and random.random() < OBSERVED_SHARE[level]:
                    obs_n += 1
                    row = {"obs_id": f"O{obs_n:03d}", "session_id": session_id,
                           "level": level, "region_id": rid, "obs_date": held_date}
                    total = 0
                    for ind in INDICATORS:
                        p = BASE_QUALITY[level] + q_mod
                        if level == 3:
                            p -= LEVEL3_PENALTY.get(ind, 0)
                        tick = int(random.random() < clamp(p, 0.05, 0.99))
                        row[ind] = tick
                        total += tick
                    row["score"] = total
                    row["score_pct"] = round(100 * total / len(INDICATORS))
                    observations.append(row)

    with open(OUT / "trainings.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(trainings[0].keys()))
        w.writeheader()
        w.writerows(trainings)
    with open(OUT / "observations.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(observations[0].keys()))
        w.writeheader()
        w.writerows(observations)

    print(f"regions: {len(REGIONS)}  trainings: {len(trainings)}  observations: {len(observations)}")


if __name__ == "__main__":
    main()
