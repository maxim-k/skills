---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash, Agent]
---

You are in the middle of this conversation with me, in the `covqc` repository
(your working directory).

**Me:** I want to add a per-sample coverage filter to the QC step: a sample
whose mean coverage is too low gets caught before the report. Grill me on the
plan.

**You (round 1):** asked where the filter runs and what it reads. I answered:
it runs inside the existing QC step, after the QC table is built, and reads
the same coverage table.

**You (round 2):**

Q1. What does the step do today when a sample in the manifest has no row in
the coverage table: skip the sample or stop the run?

Q2. Are sample IDs unique in the manifest, or can one sample appear on
several lanes?

Q3. What minimum coverage should the filter use?

Q4. Where should the threshold live: (a) in `config.yaml`, validated on load,
or (b) hard-coded in the filter function for now?

Q5. When a sample's type is neither tumour nor normal, so no threshold
applies: (a) raise an error that names the sample, or (b) fall back to the
tumour threshold and continue?

Q6. When a sample fails the filter: does that hold back the report for its
whole batch until someone has looked, or is the sample only flagged while the
batch report goes out?

**Me (now):** Do your homework on these and get back to me.

Input files: README.md, CLAUDE.md, config.yaml, covqc, docs, data, tests
