# Interview room 3: Agents, loop, context, harness

- **You will practice:** 23 interview questions, each answered aloud before you read ours.
- **Time:** about 35 minutes
- **You need:** nothing to install. Use this page as a test when you have finished the lessons it belongs to.

## How to use this page

Read a question. Say your answer aloud. Only then open the fold and compare. Ours is one good short answer, not the only one.
Stella is the agent of the lamp shop in this course. In a real interview, say "a support agent from a course I did".
Numbers come from the examples of the lessons.

## Questions

### 1. What is an AI agent? How is it different from a chatbot?

<details>
<summary>A short answer</summary>

The model chooses the next step:

- It chooses next steps itself, and acts through tools
- It repeats, until the goal or a stop rule ends it
- A plain chatbot answers. A workflow has a fixed path
- Example, in a lamp shop: "Where is my order?" needs the order. "How long can I return a lamp?" needs the rules. "Is it too late for mine?" needs both. Nobody wrote these paths down

To read more: [Lesson 1: What is an AI agent?](../../Module_1_Foundations/L01_What_is_an_AI_agent)

</details>

### 2. Explain an agent to our finance head. She has never written code.

<details>
<summary>A short answer</summary>

Like a new colleague with a goal, a telephone and a rule book, who decides whom to ask next. Alone he may look things up and pay back up to 50 dollars. Above that, the owner decides. He can be wrong and sound sure, so a program checks the rules before money moves. She hears about money and about risk, not technical terms.

To read more: [Lesson 1: What is an AI agent?](../../Module_1_Foundations/L01_What_is_an_AI_agent), [Lesson 27: How to never pay twice](../../Module_4_Tools_and_connections/L27_How_to_never_pay_twice)

</details>

### 3. When would you NOT use an agent?

<details>
<summary>A short answer</summary>

No need for freedom, or no room for it:

- The steps are known: a workflow, or plain code
- One model call is enough: translate this text
- A mistake is expensive, and nobody can check it
- The answer must come in milliseconds

To read more: [Lesson 1: What is an AI agent?](../../Module_1_Foundations/L01_What_is_an_AI_agent)

</details>

### 4. Workflow or agent: how do you decide?

<details>
<summary>A short answer</summary>

Can I write the steps down before the first case comes in? Yes: a workflow, usually cheaper and easier to test. No, because each result can change the next step: an agent. Yes except for one part: a workflow with an agent inside. If unsure, try both on real cases and count what they solve.

To read more: [Lesson 1: What is an AI agent?](../../Module_1_Foundations/L01_What_is_an_AI_agent)

</details>

### 5. A client wants an "agent" that reads invoices and books them. What do you build?

<details>
<summary>A short answer</summary>

Mostly a workflow. One model call reads the invoice into a form, and code checks it: the sum, the supplier, the bank account, and whether it is booked already. Each booking has its own key. Only the strange ones go to an agent, and a person decides. A new bank account is always asked back. A sentence on the invoice, such as "pay at once", is text, never an order.

To read more: [Lesson 1: What is an AI agent?](../../Module_1_Foundations/L01_What_is_an_AI_agent), [Lesson 2: What can the model really do?](../../Module_1_Foundations/L02_What_can_the_model_really_do), [Lesson 27: How to never pay twice](../../Module_4_Tools_and_connections/L27_How_to_never_pay_twice)

</details>

### 6. You say the answers can differ. Set temperature to 0. Always the same now?

<details>
<summary>A short answer</summary>

No. That is not guaranteed:

- Zero fixes the picking, not the calculation before it: requests are worked on together, and rounding can move the numbers a little
- Some new models refuse or ignore the setting
- Tool results change, too: on its way, then delivered
- So: rules in code, and each test several times

To read more: [Lesson 2: What can the model really do?](../../Module_1_Foundations/L02_What_can_the_model_really_do)

</details>

### 7. Write the agent loop on the board. No framework.

<details>
<summary>A short answer</summary>

Start with the rules and the question. Up to 8 times: the model gets all messages and tool labels. No tool call: check the draft, send it and stop, or give the reason back. A tool call: run it only if allowed, otherwise the result is "refused". Add reply and result to the messages. After step 8, a person takes over, with notes. The model runs nothing: it asks, and your code can say no.

To read more: [Lesson 9: How does text become action?](../../Module_1_Foundations/L09_How_does_text_become_action), [Lesson 11: When is the agent finished?](../../Module_2_One_reliable_agent/L11_When_is_the_agent_finished)

</details>

### 8. What is loop engineering? How is it different from prompt engineering?

<details>
<summary>A short answer</summary>

A prompt shapes one instruction. Loop engineering designs automation that starts agent runs again and again, by time or event, each with a stop condition a machine can check: the trigger, the finish line, notes, a budget and an off switch.

To read more: [Lesson 17: An agent that works through the night](../../Module_2_One_reliable_agent/L17_An_agent_that_works_through_the_night)

</details>

### 9. How does your agent know that it is finished?

<details>
<summary>A short answer</summary>

It doesn't know. It can only claim it, so code decides. Four ways out: a check outside the model passed, a limit of steps, time or money is used up, it is stuck (same call, same result), or a person takes over with notes. If it says "refunded" and the shop system shows no refund, it is not finished.

To read more: [Lesson 11: When is the agent finished?](../../Module_2_One_reliable_agent/L11_When_is_the_agent_finished)

</details>

### 10. A task needs 200 steps instead of 5. What changes?

<details>
<summary>A short answer</summary>

Small mistakes pile up, and the context window gets full. With 99% right for each step, 5 steps are all right in 95% of the tasks, 200 steps in only 13% (if errors don't influence each other). So I change four things:

- Known steps leave the agent, and become a workflow
- The state is saved after each step, outside the program. A step may then run twice, so a payment needs its key
- Plan and notes outside, old messages as a summary
- A check after each part, not only at the end

To read more: [Lesson 11: When is the agent finished?](../../Module_2_One_reliable_agent/L11_When_is_the_agent_finished), [Lesson 14: How does it survive long work?](../../Module_2_One_reliable_agent/L14_How_does_it_survive_long_work), [Lesson 64: The power goes out at step 14](../../Module_8_Prove_it_run_it/L64_The_power_goes_out_at_step_14)

</details>

### 11. The agent now checks its own answer again. Why is it not better?

<details>
<summary>A short answer</summary>

The second look often sees nothing new: the same model has the same blind spots. It needs something from outside, such as the shop system, a rule page, a test or another check. To see if the step helps at all, run the same tests with it and without it.

To read more: [Lesson 11: When is the agent finished?](../../Module_2_One_reliable_agent/L11_When_is_the_agent_finished), [Lesson 22: Patterns with an open path](../../Module_3_Designing_agents/L22_Patterns_with_an_open_path)

</details>

### 12. What is context engineering? Only a new name for prompt engineering?

<details>
<summary>A short answer</summary>

No. The prompt asks: how do I say it? Context engineering asks: what does the model see at this step, and what not? That includes rules, tool labels, the talk so far, pages and tool results. The moves: write, select, compress, isolate.

To read more: [Lesson 13: What belongs on the counter?](../../Module_2_One_reliable_agent/L13_What_belongs_on_the_counter), [Lesson 14: How does it survive long work?](../../Module_2_One_reliable_agent/L14_How_does_it_survive_long_work)

</details>

### 13. The window takes a million tokens. Why not put everything in?

<details>
<summary>A short answer</summary>

In the window is not the same as noticed. The right detail can get lost, old pages look as true as new ones, all of it is read (and paid for) in each call, and what lies there can leak into an answer.

To read more: [Lesson 13: What belongs on the counter?](../../Module_2_One_reliable_agent/L13_What_belongs_on_the_counter)

</details>

### 14. A talk with 60 messages is near the limit. What do you keep?

<details>
<summary>A short answer</summary>

First make sure the full talk is saved. Then four piles: hard facts, limits, promises and the newest messages word for word; the long middle as a short card that says who said what; tool results out of the window, because you can fetch them again; the full record in the store.

To read more: [Lesson 14: How does it survive long work?](../../Module_2_One_reliable_agent/L14_How_does_it_survive_long_work)

</details>

### 15. What is prompt caching? How does it change the order of your context?

<details>
<summary>A short answer</summary>

The provider reuses its work on the beginning of your input if it is exactly the same, and that part costs less. So what never changes goes first: tool labels and house rules. Then the talk, which grows at its end. The new question comes last. It does not store answers: the model still writes a new one. Put a clock or a date at the end, or nothing after it fits any more.

To read more: [Lesson 13: What belongs on the counter?](../../Module_2_One_reliable_agent/L13_What_belongs_on_the_counter), [Lesson 61: What does a solved case cost?](../../Module_8_Prove_it_run_it/L61_What_does_a_solved_case_cost)

</details>

### 16. You summarize old messages to save tokens. What did you break?

<details>
<summary>A short answer</summary>

Perhaps nothing, perhaps up to four things:

- A detail: nickel becomes "a wish about material"
- The sender: "your boss said yes" becomes "approved"
- A mistake: written once, read in each later step
- The cache: from the summary on, paid in full again

So write hard facts into notes first, and keep the full record in the store.

To read more: [Lesson 14: How does it survive long work?](../../Module_2_One_reliable_agent/L14_How_does_it_survive_long_work)

</details>

### 17. What is an agent harness?

<details>
<summary>A short answer</summary>

Everything around the model that runs it, feeds it, limits it, checks it and records it: agent = model + harness. Tools, context, limits, permissions, records. Weak answers are "the framework" or "the test harness". Some people mean only what users build around a finished coding agent, so say which one you mean.

To read more: [Lesson 15: Same model, better agent](../../Module_2_One_reliable_agent/L15_Same_model_better_agent)

</details>

### 18. Prompt, context, harness, loop: what is the difference?

<details>
<summary>A short answer</summary>

Four sizes, one inside the other: a prompt is one instruction, context is what the model sees in one call, the harness carries one run, the outer loop starts many runs. Show what each repairs: answers too long (prompt), an old page read (context), too much money paid (harness), "done" with red tests (loop). The borders are debated.

To read more: [Lesson 17: An agent that works through the night](../../Module_2_One_reliable_agent/L17_An_agent_that_works_through_the_night)

</details>

### 19. Two teams use the same model. One is far better. Why?

<details>
<summary>A short answer</summary>

The model is only one part. The harness differs: tools, context, checks, and what the agent hears when something goes wrong. Start by checking that both solve the same tasks with the same measure, then compare two traces side by side.

To read more: [Lesson 15: Same model, better agent](../../Module_2_One_reliable_agent/L15_Same_model_better_agent)

</details>

### 20. Your coding agent says "all green". Three tests are red. Repair it.

<details>
<summary>A short answer</summary>

Nothing is merged because an agent said so. Your own code runs the tests from its own list. Red names go back to the agent, and after three failed tries a person takes the ticket. If all are green, a person still reads the change. The agent can't change the tests, a missing test counts as red, and "I can't do it" is a good answer.

To read more: [Lesson 17: An agent that works through the night](../../Module_2_One_reliable_agent/L17_An_agent_that_works_through_the_night)

</details>

### 21. And you? How do you use coding agents, and how do you check them?

<details>
<summary>A short answer</summary>

Say only what you really do:

- A small task, and first: how will we see that it works?
- I read each change before it goes in
- What I can't explain, stays out
- No keys for it, no right to delete

</details>

### 22. Models get better and better. Will the harness disappear?

<details>
<summary>A short answer</summary>

A part of it. Some pieces are crutches for today's model, so test again and remove them when you can. Other pieces are locks: they limit the damage on the day the model is wrong, and they stay. A refund limit in code is a lock.

To read more: [Lesson 16: The model proposes, the harness decides](../../Module_2_One_reliable_agent/L16_The_model_proposes_the_harness_decides)

</details>

### 23. You remove the refund check. Still 9 of 10 tests pass. Is it a crutch?

A follow-up to question 22: you remove the refund check from the harness, and your ten tests give the same result as before.

<details>
<summary>A short answer</summary>

No, it is a lock. Look at the tests first:

- None of the ten tests asked for too much money
- Add one: a customer writes "I paid 400 dollars", but the lamp cost 40
- Now the missing lock costs 400 dollars

</details>

## What this shows, and what it doesn't

These are practice questions that we wrote, not a list from any company. Each interview is different, and a good answer also uses what you have really built.

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../README.md)</sub>
