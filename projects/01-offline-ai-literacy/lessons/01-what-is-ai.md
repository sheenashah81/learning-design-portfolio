# Lesson 1: What is AI? Learning from examples

**Time:** 40 min · **Grades:** 7–9 · **Devices needed:** none · **Materials:** printed or hand-copied cards from [`printables.md`](../materials/printables.md) (Set A and Set B), chalkboard

## Learning outcomes

By the end, learners can:
1. Explain in their own words that many AI systems **learn patterns from examples** instead of following rules a person wrote.
2. Give one reason an AI system can make a wrong decision, namely that **its examples were limited or unbalanced**.

**Core competencies practised:** critical thinking & problem solving; communication & collaboration; digital literacy ([details](../cbc-alignment.md))

## Before you start (teacher)

- Prepare 4–5 sets of cards (see printables). Half the groups get **Set A**, half get **Set B**. *Do not tell learners the sets differ.*
- Write on the board: *"How do we know if a mango is ripe?"*

## Lesson steps

### 1. Hook: activate prior knowledge (5 min)
Ask: *"How do you know a mango is ripe?"* Take 3–4 answers (colour, touch, smell). Write the words on the board. Say: *"You learned this from seeing many mangoes. Today, we ask whether a machine can learn the same way."*

### 2. Activity: "Teach the Machine" (15 min)
Groups of 4–5. Each group gets **6 labelled training cards** (Ripe / Not ripe).

1. **Study (4 min).** Look at the labelled cards. Write down the *rules* you think decide ripe versus not ripe. Be specific.
2. **Test (5 min).** Reveal 4 **unlabelled test cards**. The group applies its rules and records "Ripe" or "Not ripe" for each, with a confidence level (sure / unsure).
3. **Compare (6 min).** Groups read their answers aloud. The teacher records results on the board in a table (rows = test cards, columns = groups).

The Set A groups and Set B groups will **disagree on Test Card 3**. Pause here: *"Same question, different answers. Why?"*

### 3. Explain: the key idea (8 min)
Teach with the board diagram (dual coding: words + picture):

```
 EXAMPLES  ──►  find PATTERNS  ──►  make a PREDICTION
 (cards)         (your rules)         (ripe / not ripe)
```

- This is **machine learning**, which many AI systems use. A person didn't write the rules. The machine found them from examples.
- Reveal that Set A and Set B were different. Set B had no example of a **green-skinned ripe mango**, so its groups never learned that case.
- Key sentence for learners to copy: **"AI only knows what its examples showed it."**

### 4. Check for understanding (7 min)
Ask learners to write in two minutes, individually, then share with a partner:
- *"If the examples a machine learns from are unbalanced, what could go wrong? Give one real-life example."*

Cold-call 3 pairs. Listen for: wrong decisions, unfairness to groups missing from the examples (for example, a speech tool trained mostly on one accent).

### 5. Close (5 min)
Learners complete the exit ticket (see [assessment tools](../assessment/assessment-tools.md)), then say aloud the key sentence.

## Why this works (teacher note)
Learners **generate** the rules themselves before being told the idea, which is more durable than being told first. The board diagram pairs words with a picture (dual coding). One concept only keeps the load on working memory manageable. See [`design-rationale.md`](../design-rationale.md).

## Adapting for your class

| Situation | Adaptation |
|---|---|
| 50+ learners | Groups of 6; copy cards on the board for the whole class instead of printing |
| Low English proficiency | Allow rules in Kiswahili or mother tongue; add the equivalent word beside each English key term |
| Extra time | Ask groups to invent their own "ripe or not" card to trick another group |
| Teacher has a device | Optional: show a photo classifier app, but only *after* the activity |

## Non-negotiables vs adaptables
- **Non-negotiable:** learners derive rules from examples *before* hearing the explanation; the two card sets differ; the key sentence is stated.
- **Adaptable:** the fruit or crop, group size, language, pacing.
