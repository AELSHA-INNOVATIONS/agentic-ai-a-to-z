# Interview room 1: How these interviews work

- **You will practice:** 8 interview questions, each answered aloud before you read ours.
- **Time:** about 10 minutes
- **You need:** nothing to install. Use this page as a test when you have finished the lessons it belongs to.

## How to use this page

Read a question. Say your answer aloud. Only then open the fold and compare. Ours is one good short answer, not the only one.
Stella is the agent of the lamp shop in this course. In a real interview, say "a support agent from a course I did".
Numbers come from the examples of the lessons.

## Questions

### 1. What is an agent? Four moves, 45 seconds.

The four moves: the answer in one sentence, why, an example, and the limit.

<details>
<summary>A short answer</summary>

- A model chooses the next steps itself, acts with tools, and repeats, until the goal or a stop rule ends it
- Why: I can't write the steps down in advance
- Example: "Something is wrong with my lamp." It looks up the order. Not delivered: it asks the parcel company. Broken: it reads the warranty rule
- Limit: if I know the steps, I build a workflow

To read more: [Lesson 1: What is an AI agent?](../../Module_1_Foundations/L01_What_is_an_AI_agent)

</details>

### 2. Why don't you let a person approve every refund?

<details>
<summary>A short answer</summary>

A person may see what no rule knows, and can stop a wrong payment. But the customer waits, and people who are asked too often click yes without reading. So small refunds, checked in code, go to the agent (up to 50 dollars for each customer in 30 days). Above that, a person decides. And we measure how often the answer is no.

To read more: [Lesson 23: When a person must say yes](../../Module_3_Designing_agents/L23_When_a_person_must_say_yes), [Lesson 27: How to never pay twice](../../Module_4_Tools_and_connections/L27_How_to_never_pay_twice)

</details>

### 3. "I want it fully autonomous," says your manager. You disagree. And now?

<details>
<summary>A short answer</summary>

Don't say only no. Offer a plan. Ask what one wrong action costs, and what can be undone. Looking things up: alone from day one. Large refunds and deleting: a person first. Agree on a number of checked cases, then give a little more freedom. If the manager still insists, write down the risk and who decided.

To read more: [Lesson 20: From the job to a design](../../Module_3_Designing_agents/L20_From_the_job_to_a_design)

</details>

### 4. 20 of 20 tests are green. So your agent is perfect, right?

<details>
<summary>A short answer</summary>

Twenty of twenty:

- No. A good start, but not a proof
- Wrong in 1 of 10 cases: still 20 in a row, about 1 time in 8, if no case influences another
- So: more real cases, repeat them, watch it live

To read more: [Lesson 57: How do you know your agent works?](../../Module_8_Prove_it_run_it/L57_How_do_you_know_your_agent_works)

</details>

### 5. Refunds go out twice. What do you do first? And then?

<details>
<summary>A short answer</summary>

First stop the damage: the agent pays nothing, and refunds wait for a person. Then read the trace of one double payment. In the room's example, the first try got no answer, and the second try used a different key, because the time was part of the key. For the bank, that is two wishes. So the repair is one key for each refund, the same on every try. Test it: lose the bank's answer on purpose. Then compare your book with the bank's, to find who was already paid twice.

To read more: [Lesson 27: How to never pay twice](../../Module_4_Tools_and_connections/L27_How_to_never_pay_twice)

</details>

### 6. "Design a support agent for a lamp shop." Your first three questions?

<details>
<summary>A short answer</summary>

Ask before you draw:

- What do people write about, and how often?
- What does a wrong answer cost? And a wrong refund?
- What may it read, and what may it change?

To read more: [Lesson 19: From "we need an agent" to a clear job](../../Module_3_Designing_agents/L19_From_we_need_an_agent_to_a_clear_job)

</details>

### 7. "Have you used A2A with a partner?" You haven't. What do you say?

A2A is a protocol: one agent gives a job to an agent of another company.

<details>
<summary>A short answer</summary>

"No, I haven't built that yet." Then:

- Say what you know: the job gets its own ID and a state, so you can ask how it is going
- Say how you'd act: no answer means unknown, not failed. Look first, and repeat only with the same case number, if you agreed on one. Then a person calls
- Say how you'd find out: build a small test partner that goes silent on purpose

To read more: [Lesson 46: MCP goes down, A2A goes across](../../Module_6_Teams/L46_MCP_goes_down_A2A_goes_across)

</details>

### 8. Tell me about an agent you built. What broke? What did you change?

<details>
<summary>A short answer</summary>

It can be small, and it must be true:

- What it was, and which part was mine
- What broke, and the line in the trace
- What I changed, and the test for it
- What it still can't do

To read more: [Lesson 13: What belongs on the counter?](../../Module_2_One_reliable_agent/L13_What_belongs_on_the_counter)

</details>

## What this shows, and what it doesn't

These are practice questions that we wrote, not a list from any company. Each interview is different, and a good answer also uses what you have really built.

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../README.md)</sub>
