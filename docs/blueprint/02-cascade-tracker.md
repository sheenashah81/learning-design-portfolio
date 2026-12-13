# PROJECT 02: Teacher-training cascade tracker & QA dashboard

## Snapshot

**Status: data created; dashboard views 1 to 3 built.**

**How it connects to Project 01:** *Project 1 designs the training and how to observe it. Project 2 shows how I would track how well it's being delivered across a whole programme.*

**Important:** Project 2 uses **invented data**. It demonstrates a *method*, not a result.

---

## Step 1. Write the plan before building

**What:** a plan for a dashboard that tracks a training cascade.

**Why:** big programmes train people in layers, called a **cascade**:

```
Master Trainers → Trainers → Teachers → Learners
  (few, expert)     (more)     (many)     (most)
```

At each hand-off some people drop out and quality can fall. A programme manager needs to see **where** and **when**, so they can step in. Tracking reach, drop-off and quality across the layers is a normal part of programme monitoring and evaluation (M&E).

**How:** I listed five questions the dashboard must answer, then chose how to build it.

| Question | |
|---|---|
| 1. Reach | How many people at each level have been trained, against target? |
| 2. Drop-off | Where do we lose people between levels? |
| 3. Quality | Do observation scores fall down the cascade? Which regions? |
| 4. Timeliness | Are trainings running late? |
| 5. Action | Which regions need support first? |

**Build choice:** a static web page (HTML and JavaScript) reading CSV files. It opens in any browser and can be hosted free on GitHub Pages. The cascade is 3 levels (Master Trainers → Trainers → Teachers) across 4 fictional regions.

**What this tracks:** mainly the **training of the adults**: who turned up and how well it was delivered. It does not track learner outcomes.

**Result:** this step.

---

## Step 2. Create the data (synthetic)

### 2a. What we are making
**Three spreadsheets of invented training records** for a fictional programme: 4 regions, 3 levels, 80 training sessions, 75 classroom observations.

### 2b. Why invented ("synthetic")
- I don't have real programme data, and real data about teachers and learners would raise privacy and ethics problems.
- A portfolio can still show **method**: how I'd structure, track and display programme data.
- It must always be labelled synthetic.

### 2c. Why write a script instead of typing the data
A **script** is a text file of instructions that the computer follows. Instead of typing 80 rows by hand, I wrote instructions, and running them produces the spreadsheets. Anyone can re-run it and get the same result, so the work is checkable.

**What the script does, in plain steps:**
1. For each of the 4 regions and each of the 3 levels, create training sessions: 1 Master Trainer session of 6 people, 4 Trainer sessions of 5 people, 15 Teacher sessions of 20 people.
2. Give each session a planned date, then the date it was actually held. Some run a few days late.
3. Decide how many invited people turned up, using a "turn-up rate" per level: about 97% for Master Trainers and about 82% for Teachers.
4. For most sessions, create a classroom observation: the 8 checklist items from Project 01, each ticked or not ticked.
5. Save everything into three spreadsheets: `regions.csv`, `trainings.csv`, `observations.csv`.

**What is a "fixed seed"?** The script uses randomness so the data looks natural, not identical. A **seed** is the starting point of the random numbers. Fixing it is like shuffling a deck of cards the same way every time. Anyone who runs the script gets exactly the same data.

### 2d. Why build a "story" into the data
A dashboard of flat, random numbers shows nothing. Real programmes tend to show certain patterns, so I made the invented data show them too. This is the dashboard's reason to exist: **to make problems visible so someone can act.**

| What "the story" says | In plain words | Numbers in the data |
|---|---|---|
| **Attendance falls down the cascade** | Going from the top group to the bottom, fewer invited people turn up | Master Trainers 96% → Trainers 88% → Teachers 81% |
| **Quality falls down the cascade** ("dilution") | Observed teaching quality drops at each level | 91% → 79% → 63% |
| **One region is weaker** | One fictional region does worse at teacher level | Coastal Belt 49%, others 65–70% |
| **One region runs later** | Its sessions are held more days after the planned date | Coastal Belt about 10 days late, others 4–6 |

**What "quality" means:** each observed session is scored on the 8-item checklist from Project 01. *Score = items ticked ÷ 8.* So "63%" means observers ticked about 5 of 8 items on average. **That is the link between the projects.**

**What "49%" means:** the average score across all observed teacher-level sessions in Coastal Belt.

**What "10 days late" means:** the average of (date held − date planned) across Coastal Belt sessions.

**Where the numbers come from:** I set them as *dials* in the script, and the script then added a little randomness.

| Level | Sessions per region × people planned | Turn-up rate (dial) | Quality score (dial) |
|---|---|---|---|
| Master Trainer | 1 × 6 | about 97% | about 94% |
| Trainer | 4 × 5 | about 90% | about 84% |
| Teacher | 15 × 20 | about 82% | about 70% |

*Coastal Belt dial adjustments:* 8 points lower turn-up, 18 points lower quality, 6 days later. Final numbers differ slightly from the dials because of the randomness.

**These numbers are invented to illustrate a dashboard.** They say nothing about any real programme.

### 2e. How I checked the data
After generating it, I calculated averages from the spreadsheets (simple arithmetic, not graphs) to confirm the data showed what I intended.

**The first run did not.** Trainer attendance came out higher than Master Trainer, and the "weak" region didn't look weak, because the effect was too small against the random variation (only about 10 observations per region). I strengthened the dials, fixed which two sessions weren't held, and re-ran it.

### 2f. What I do *not* claim
Which of the 8 checklist items is weakest. With only about 55 teacher-level observations, the ranking changes by chance. In the final data "exit ticket" happened to be lowest, though I had aimed for "retrieval starter". The dashboard must not state a conclusion the data can't reliably support. In real M&E, small samples don't justify strong claims.

### 2g. A simplification to be honest about
Project 01's observation checklist was written for a **teacher's lesson with learners**. Here I use the same 8 items to score **training sessions at every level**. The practices are the same (attempt first, retrieval starter, check understanding), so it is reasonable, but not a perfect fit. A fuller version would have a separate training-session checklist, or a final level for classroom lessons with learners.

### 2h. Result
`projects/02-cascade-tracker/data/`: `generate_data.py`, `regions.csv`, `trainings.csv`, `observations.csv`, and a data guide `README.md`.

---

## Step 3. Build the dashboard, one view at a time

Each view gets its What / Why / How written here first.

### View 1: Reach and drop-off (built)

**What:** a chart and a small table showing, for each level, how many people attended against the target, as a percentage. A second table splits the teacher level by region.

**Why:** it answers questions 1 and 2 (how many people have we trained against target, and where do we fall short?). A programme manager looks at this first. If a level or region is well behind, that is where to ask questions.

**How:**
1. Read the targets from `regions.csv` and the people present from `trainings.csv`.
2. Add up people present at each level and divide by the target. That is the **reach**.
3. Show one bar per level with the target marked, and below it the teacher level by region.

**What it shows (from the invented data):**

| Level | Target | Present | Reach |
|---|---|---|---|
| Master Trainer | 24 | 23 | 96% |
| Trainer | 80 | 70 | 88% |
| Teacher | 1,200 | 945 | 79% |

| Teacher level, by region | Target | Present | Reach |
|---|---|---|---|
| Northern Plains | 300 | 246 | 82% |
| Lake Basin | 300 | 254 | 85% |
| Coastal Belt | 300 | 192 | 64% |
| Central Highlands | 300 | 253 | 84% |

Coastal Belt is lowest, partly because two of its teacher sessions were never held.

**One limit to state on the dashboard:** the data counts attendances per session, not named individuals, so we cannot follow the same person from one level to the next. "Drop-off" here means reach falls short of target at each level.

**How it was built, in order:**
1. **Chose the form.** One measure (reach against target), so simple bars in one colour: the full bar is the target, the filled part is who attended.
2. **Copied the data for the browser.** `data/build_data_js.py` turns the three CSV files into `dashboard/data.js`, because a page opened by double-click cannot read CSV files itself.
3. **Wrote the page.** `dashboard/index.html` adds up attendance per level and region, divides by target, and draws the bars.
4. **Added reading aids.** A "synthetic data" banner, a plain sentence under each chart, hover details, a table view, and a "what this cannot tell you" box.
5. **Checked it.** I took a screenshot of the page and compared its numbers with the figures calculated from the data.

**Result:** `projects/02-cascade-tracker/dashboard/index.html`. Double-click it to open in a browser.

**Built with AI assistance.**

### View 2: Quality down the cascade

**What:** average observation score for each level, and for each region at teacher level.

**Why:** reach shows who turned up; it does not show whether the training was any good. Quality can fall as training passes down (dilution), and a manager needs to know where to send coaching.

**How:**
1. Each observed session has a score: items ticked out of the 8 checklist items.
2. Average those scores for each level, and for each region at teacher level.
3. Show how many sessions each average is based on, because an average from very few sessions is shaky.
4. Do not rank individual checklist items; the data is too thin to support it.

**What it shows (from the invented data):** quality falls from 91% (Master Trainers, 4 sessions observed) to 79% (Trainers, 16) to 63% (Teachers, 55). At teacher level, Coastal Belt averages 49% against 65–70% elsewhere.

**What a manager would do with it:** send coaching to Coastal Belt first, and check why its sessions run late or are not held.

**Result:** built below View 1 in `projects/02-cascade-tracker/dashboard/index.html`.

### View 3: Timeliness and who needs support first

**What:** average days late for each region, and a table showing which warning flags each region has.

**Why:** a manager has limited coaching time and needs to decide where to go first.

**How:**
1. Days late = date held minus date planned, averaged over held sessions (sessions early or on time count as 0).
2. Flag a region when teacher reach is below 75%, teacher quality is below 60%, sessions average more than 7 days late, or any session was not held.
3. Sort regions by number of flags.

**The thresholds (75%, 60%, 7 days) are example choices**, not standards. A real programme would agree its own. No combined score is used, so anyone can see why a region is flagged.

**What it shows (from the invented data):** Coastal Belt has all four flags and runs about 10 days late, against 4 to 6 elsewhere. The other three regions have none.

**Result:** built below View 2 in the dashboard.

