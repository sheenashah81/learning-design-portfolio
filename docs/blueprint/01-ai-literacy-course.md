# PROJECT 01: Offline-first AI literacy course for teachers and learners

## Snapshot (the bird's-eye view)

**Status: designed, not delivered.** Nothing here has been taught, piloted or measured with real teachers or learners. It is a design for a scenario, plus a plan for how it would be measured.

**The scenario:** secondary schools in Kenya with little or no internet, at most one teacher device, and large classes (about 40–60 learners). Teachers have had little chance to learn about AI themselves, so the course teaches the teachers first, and then they teach the learners.

**The two layers:**

```
Trainer  ──►  Teachers  ──►  Learners (Grades 7–9, ages about 12–15)
        3-hour PD session      4 lessons × 40 minutes
```

**In one sentence:** a 3-hour session where teachers learn about AI and how to teach it, followed by four 40-minute paper-and-chalkboard lessons the teachers then teach, with tools to check that it worked.

---

## Step 1. Fix the constraints first

**What:** a short list of real-world limits that every later choice must respect.

**Why:** a lesson that assumes a laptop per learner would fail in the very classrooms it is meant for. Deciding the limits first stops us designing something unusable.

**How:** I wrote down the conditions: large classes, little or no internet, at most one teacher device, the Kenyan curriculum (CBC/CBE), English and Kiswahili, and teachers who must be able to *teach* the content, not only use it.

**Result:** the "Problem" section of `projects/01-offline-ai-literacy/README.md`.

---

## Step 2. Decide what learners should be able to do

**What:** four lessons in a deliberate order: **how AI works → how to use it → how to check it → how to use it rightly.**

**Why:** each lesson builds on the one before. "How to check it" gets a full lesson because accepting AI answers without checking is the main risk for learners. Each lesson holds **one core idea**, because working memory is limited.

**How:** I wrote one learning outcome per lesson and fitted each into a 40-minute slot.

| # | Lesson | Time | Learners will be able to… |
|---|---|---|---|
| 1 | What is AI? | 40 min | Explain that AI learns patterns from examples and can be wrong when its examples are unbalanced |
| 2 | Giving clear instructions | 40 min | Improve a vague prompt using Who / What / Context / Format |
| 3 | Verify it! | 40 min | Apply three checks (Source? Second source? Makes sense?) to an AI claim |
| 4 | Using AI responsibly | 40 min | Judge a use of AI as green, amber or red (honest? safe? fair?) and discuss AI and local jobs |

Lessons 2–4 each open with a 5-minute **retrieval starter** that recalls the previous lesson.

**Result:** `lessons/01` to `lessons/04`.

---

## Step 3. Make the activities work without devices

**What:** printable **cards** that stand in for a computer.

**Why:** with no devices, each activity needs something physical to work on. The cards *are* the material. They also let a teacher with 50 learners run the activity by hand-copying slips of paper, and the answer keys let a non-specialist teach it with confidence.

**How:** one card set per lesson. ("Learners" below means the Grade 7–9 students. In the teacher PD, the teachers do the same activity as if they were the learners.)

### Lesson 1: the mango cards (how AI learns)
**Big idea:** many AI systems are not given rules by a person. They are shown many examples and work out the rules themselves, so they can only be as good as their examples.

**A card looks like this:** *Yellow skin, soft, sweet smell → **Ripe*** or *Green skin, hard, no smell → **Not ripe***.

**What happens:**
1. A group gets **6 labelled cards**. In AI language these are the **training data**: examples with the answers already given.
2. The group writes down the **rules** it thinks decide ripe or not ripe. The learners are playing "the machine", finding the pattern.
3. The teacher hands out **4 unlabelled cards**. These are the **test data**. The group applies its rules, as a machine would.
4. **The twist:** half the groups got a set (A) that includes a *green-skinned ripe mango*. The other half got a set (B) without it. Both get the same test card: *Green skin, soft, sweet smell.* Set A says "Ripe" and Set B says "Not ripe".
5. The teacher asks: *"Same question, different answers. Why?"* Because B's examples never showed that case.

**Why it helps:** learners *see* that **AI only knows what its examples showed it**. That explains why AI can be wrong or unfair when its examples are unbalanced. For instance, a speech tool trained mostly on one accent may misunderstand others.

### Lesson 2: weak vs strong prompts (how to use AI)
**Big idea:** the instruction you give an AI tool decides how useful the answer is.
**The cards:** two printed examples side by side. P1 is vague ("Tell me about photosynthesis") with a vague answer. P2 is clear ("Explain photosynthesis to a Grade 7 learner, use a maize plant, 5 short sentences") with a clear answer.
**What learners do:** work out what P2 added, and discover the four parts: **Who, What, Context, Format.**

### Lesson 3: fact-check cards (how to check AI)
**Big idea:** AI can sound completely sure and still be wrong.
**The cards:** 8 short statements written as if an AI said them. Some are true, some false, and one has an invented source. For example, *"Mount Kenya is the tallest mountain in Africa"* is false (it's Kilimanjaro), and *"According to Dr. Amani Mwangi (2019), 87% of learners prefer AI"* is invented.
**What learners do:** sort each card into True / False / Can't tell and name the check they'd use: **Source? Second source? Makes sense?** The teacher holds the answer key.
**Why cards:** it's a safe way to practise. Mistakes are planted on purpose.

### Lesson 4: scenario and job cards (how to use AI rightly)
**Big idea:** knowing *when* to use AI matters as much as how.
**Scenario cards:** short situations, for example *"A learner hands in an essay written entirely by AI and says they wrote it."* Learners decide green (fine), amber (take care) or red (not appropriate) and justify it using **honest, safe, fair.**
**Job cards:** jobs from the community (farmer, nurse, shopkeeper, teacher). Learners discuss how AI might help and what only a person can do.

**Result:** `materials/printables.md`, which includes answer keys.

---

## Step 4. Train the teachers

**What:** a 3-hour teacher session where teachers experience the lessons *as learners*, then adapt and practise teaching them.

**Why:** the learner lessons only work if teachers understand AI themselves and can teach the lessons well. Training also tends to lose quality as it passes from trainer to teacher, so the design names what **must not change** (non-negotiables) and what teachers **may adapt**.

**How:** the teachers do the same activities the learners will, then step out of the learner role and ask "what did the trainer do, and why?".

| | **Teacher session** | **Learner lessons** |
|---|---|---|
| Who learns | Secondary teachers | Grade 7–9 learners |
| Who teaches | A trainer | The teacher who attended |
| Time | 3 hours, once | 4 × 40 minutes |
| Aim | Understand AI **and** be able to teach it | Understand AI, use it, check it, use it rightly |
| **Extra for teachers** | The learning science behind each activity; what must not change vs what they may adapt; a 7-minute practice teach; a commitment plan | none |

**What is the same:** the activities. **What is different:** teachers experience each activity twice, first as a learner and then as a teacher.

**The session in outline:**

| Time | Segment |
|---|---|
| 0:00 | Welcome and confidence survey (baseline) |
| 0:10 | Experience Lesson 1 as learners |
| 0:40 | Unpack it: what did the trainer do, and why? |
| 0:55 | Experience Lesson 2, then unpack |
| 1:15 | Break |
| 1:30 | Experience Lesson 3, then unpack |
| 2:00 | Experience Lesson 4, then unpack |
| 2:20 | Plan an adaptation, then practise teaching a 7-minute segment in groups of three |
| 2:50 | Commitment plan and closing survey |

**Covers all four lessons.** Two parts are shortened (Lesson 2's rewrite practice and Lesson 4's work cards), which teachers read before teaching. Timings are untested estimates.

**Result:** `facilitator-guide.md`. It is an agenda with facilitator tips, not a word-for-word script.

---

## Step 5. Decide how we would know it worked

**What:** four simple tools, plus the Project 2 dashboard.

**Why:** a programme that cannot show whether it worked cannot improve. This is a **plan**. None of these tools has been used with real people.

| Question | Tool | When | Who uses it | Status |
|---|---|---|---|---|
| Did each lesson get its key idea across? | Exit ticket (tool A) | End of each lesson | Teacher | Designed, never used |
| Can learners explain, prompt, verify and judge responsibly? | Learner rubric (tool B) | End of the four lessons | Teacher | Designed, never used |
| Was the lesson taught as designed? | Observation checklist (tool C) | Within about 4 weeks of the PD | Peer or head of department | Designed, never used |
| Do teachers feel more able to teach it? | Confidence survey (tool D) | Before and after the PD | Trainer | Designed, never used |
| Was training delivered across the programme (turnout, quality, timing)? | Project 02 dashboard | Throughout a programme | Programme manager | **Demonstration only, with invented data** |

**Result:** `assessment/assessment-tools.md`.

---

## Step 6. Say where the science comes from, and what is unproven

**What:** a rationale linking each design choice to learning science, plus an honest statement of what we have and haven't done.

**Why:** I use neuroscience only where it changes what a teacher does on Monday morning:
- **Retrieval practice:** recalling something strengthens memory more than re-reading it.
- **Spacing:** revisiting ideas over time beats cramming.
- **Cognitive load:** working memory is limited, so teach one idea at a time.
- **Dual coding:** words plus pictures support understanding.

I deliberately left out myths such as "learning styles" and "left-brain/right-brain". Saying what is untested builds trust.

| We **have** | We have **not** |
|---|---|
| A complete design: lessons, teacher session, materials, measurement tools | Taught any of it to real teachers or learners |
| A learning-science rationale, with reference details checked online (December 2026) | Collected any real data |
| A plan for how to measure | Shown that any of it works |
| | Mapped it to specific curriculum strands (only to core competencies) |

**Future step (not planned now):** a small pilot would be the way to turn this design into evidence. For now the portfolio presents it honestly as a design.

**Result:** `design-rationale.md`, `cbc-alignment.md`, and the README's Limitations.

---

## Step 7. Build one lesson from a curriculum design

**What:** a 40-minute Grade 7 lesson on classifying computers, built from KICD Pre-Technical Studies (revised 2024), sub-strand 1.3.

**Why:** Steps 1 to 6 started from our own outcomes. This step starts from the curriculum's requirement and works out how to deliver it without internet. A **sub-strand** is one topic within a larger **strand** (theme).

**Why computers and not AI here?** The AI lessons remain the main project. The outcomes of sub-strand 1.3 are about computers and do not mention AI, so I did not force a match. This extra lesson shows how I work from a curriculum requirement; the mango activity can follow it as an optional extension.

**How:** read the outcomes, choose one, replace the video with card sorting, and state what the lesson does not cover (using a real computer).

**Result:** `lessons/curriculum-linked-classifying-computers.md`. Draft, not taught.

---

## Project 01: where every file is

| What | File |
|---|---|
| Overview and limitations | `projects/01-offline-ai-literacy/README.md` |
| Teacher session | `facilitator-guide.md` |
| Learner lessons | `lessons/01` to `lessons/04` |
| Curriculum-linked lesson | `lessons/curriculum-linked-classifying-computers.md` |
| Cards and answer keys | `materials/printables.md` |
| Measurement tools | `assessment/assessment-tools.md` |
| Learning-science reasoning | `design-rationale.md` |
| Curriculum mapping | `cbc-alignment.md` |

## Project 01: not yet done
The four AI lessons are not mapped to specific KICD curriculum strands.
