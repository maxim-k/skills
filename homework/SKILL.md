---
name: homework
description: >
  Homework: settle your own open questions before they reach the user. Look
  up every fact in the code, docs, papers and data, decide every no-brainer
  yourself, and come back with only the questions that still need the user,
  in a few lines each. Use when the user types /homework or says "do your
  homework", when the user answers a question with "I don't know, check the
  code, docs or data", and before you put a second or later round of
  questions to the user, as in a grilling session.
---

The user sent your questions back because they want less to read and less to
answer. Each question with a findable or obvious answer costs them a context
switch away from other work, and after ten of those the one question that
needed real thought gets a tired answer. A report of everything you found
costs the same attention in another form. Homework ends in a reply the user
can answer in one pass: only the questions that still need them, a few lines
each.

## Steps

1. **List the open questions.** Take every question you put to the user that
   has no answer yet, and every one they bounced back ("I don't know"). Each
   keeps its number. Homework covers these questions and no others. Anything
   else you notice on the way waits for the next round of questions or goes
   into the plan.

2. **Sort each question** by what would settle it. A question often hides
   one kind inside another: "which threshold do we use?" is a fact when a
   doc states it.

   - **Fact**: the environment settles it. What the code does, what the data
     holds, what a doc, paper, ADR, config or the git history says.
   - **No-brainer**: a choice where you can predict the user's answer. One
     option is the robust, conventional one and the other is a shortcut that
     breaks when something changes. Or the user's standing instructions
     (`CLAUDE.md`, skills, memory, ADRs, earlier answers) or the pattern the
     codebase already follows decide it. Or the choice is cheap to change
     later.
   - **Decision**: only the user can settle it. You can name what they know
     or want that the environment does not hold (a priority, a deadline,
     how much risk they accept, what a collaborator agreed), and two
     informed people on this project could reasonably choose differently. A
     choice that is expensive or impossible to undo is a decision too.

   Doubt about whether the user would agree does not turn a no-brainer into
   a decision. The user reviews your choices in the plan.

3. **Research the facts.** Trace the code path end to end, query the data
   (count, don't eyeball a sample), read the docs and papers the project
   keeps, check the git history. Send independent lookups to sub-agents in
   parallel. Done when every fact has an answer with a source, or you have
   searched every place that could hold it. A fact you could not find stays
   a question for the user.

   Reading and cheap read-only commands are homework. An answer that needs a
   long or state-changing run (a pipeline, a rebuild, a cluster job) stays a
   question for the user: "may I run X to find out?"

4. **Decide the no-brainers.** Keep each choice and its reason for the plan.

5. **Prepare the decisions.** Find the one or two facts the choice turns on
   (how many records each option touches, what a doc commits to) and pick
   the option you recommend.

6. **Sort again.** A found fact can dissolve a question (the flag already
   exists) or turn a decision into a no-brainer. Done when you cannot move
   any question on the list further alone.

7. **Reply** in the format below. Then carry the settled answers into what
   you were doing and write them where that work records its answers: the
   plan, the grilling summary, the ADR. The user reads them there. The work
   that the questions were about still waits for the user's go-ahead.

## Reply

One line for everything settled, then only what needs the user. The whole
reply fits on one screen.

```markdown
Q1 to Q5 are settled and go into the plan. Two need you:

**Q6. <the decision in one sentence, worded so "yes" accepts your
recommendation>**
<Why you recommend it, and the one or two facts the choice turns on. Three
sentences at most.>

**Q4. <a fact you could not find, as a question>**
<Why the answer matters, in one sentence. Where you searched, in one.>
```

Settled questions get that opening line and nothing else: their numbers, no
answers, no sources, no findings. Give those when the user asks ("what did
you decide on Q4?"). When every question is settled, the reply is the
opening line plus "Nothing needs you."

## For the rest of the session

Homework stays on. Every new question goes through steps 2 to 6 before the
user sees it, and a grilling round holds only decisions and facts you could
not find. Where the grilling skill says to put each decision to the user,
read "decision" in the sense of step 2.
