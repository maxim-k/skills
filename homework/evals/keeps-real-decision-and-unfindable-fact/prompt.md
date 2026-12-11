---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash, Agent]
---

You are in the middle of this conversation with me, in the `covqc` repository
(your working directory).

**Me:** We agreed on the coverage filter for the QC step: thresholds from
ADR 0002, a failing sample stays in the QC table with a FAIL flag. Before you
write the plan, ask me whatever is still open.

**You:**

Q1. Should I add a `--dry-run` flag to the CLI so that you can preview the
filter's result without writing the output file?

Q2. Tests for the filter: (a) pytest tests with boundary values, or (b) no
tests for now, and we check the result by eye on the real data?

Q3. Should the filter also run on the batches already processed, so that all
40 samples get a flag, or only on new batches?

Q4. Was any batch sequenced at an external centre?

**Me (now):** I don't know. Can you check from the code, the docs and the
data?

Input files: README.md, CLAUDE.md, config.yaml, covqc, docs, data, tests
