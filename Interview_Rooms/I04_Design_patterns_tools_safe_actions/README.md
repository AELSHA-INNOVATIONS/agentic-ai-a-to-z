# Interview room 4: Design, patterns, tools, safe actions

- **You will practice:** 23 interview questions, each answered aloud before you read ours.
- **Time:** about 35 minutes
- **You need:** nothing to install. Use this page as a test when you have finished the lessons it belongs to.

## How to use this page

Read a question. Say your answer aloud. Only then open the fold and compare. Ours is one good short answer, not the only one.
Stella is the agent of the lamp shop in this course. In a real interview, say "a support agent from a course I did".
Numbers come from the examples of the lessons.

## Questions

### 1. "Build us an agent." What do you ask first?

<details>
<summary>A short answer</summary>

First the job, then the technology:

- Job: for whom, how often, what must be true at the end?
- Success: one number that pushes, one that holds back. For example: 9 of 10 cases without a person, and 0 wrong refunds
- Damage: what does a mistake cost? Can it be undone?
- Reach and limits: read, change, steps, time, money
- Person: who says yes, and who takes over?

And perhaps no agent at all: if you can write the steps down, a workflow is enough.

To read more: [Lesson 19: From "we need an agent" to a clear job](../../Module_3_Designing_agents/L19_From_we_need_an_agent_to_a_clear_job)

</details>

### 2. Which parts of an agent do you design?

<details>
<summary>A short answer</summary>

The model, and around it: instructions, tools, context and memory, the loop with its limits, guardrails, tests and traces. Don't only name a part: say what breaks without it. No limit can mean hundreds of calls in one night.

</details>

### 3. How do you choose the model?

<details>
<summary>A short answer</summary>

My own cases decide:

- Right result, and the right tool calls, again and again
- Waiting time, and the price of a SOLVED case. A cheap model that sends more cases to a person can cost more
- Before all tests: where may the data go?
- A small model for easy steps, a strong one for hard steps

To read more: [Lesson 20: From the job to a design](../../Module_3_Designing_agents/L20_From_the_job_to_a_design), [Lesson 61: What does a solved case cost?](../../Module_8_Prove_it_run_it/L61_What_does_a_solved_case_cost)

</details>

### 4. A solves 8 of 10 cases, B solves 9. Do you take B?

<details>
<summary>A short answer</summary>

Not yet. One more case can be luck. After 8 of 10, the true rate may lie anywhere between about 49 and 94 percent (the 95% range). Take more cases, the same ones for both.

To read more: [Lesson 59: What can ten numbers say?](../../Module_8_Prove_it_run_it/L59_What_can_ten_numbers_say)

</details>

### 5. Where do you put the human in the loop?

<details>
<summary>A short answer</summary>

Decide it for each action, not for the whole agent. Look up an order: alone. Refund up to 50 dollars: alone, with limits in code. Above 50: the agent prepares, the owner decides. Not sure: a person takes over. If a person must approve everything, they soon click yes without reading. The person sees the exact action and the evidence, not a summary, and silence is never a yes.

To read more: [Lesson 20: From the job to a design](../../Module_3_Designing_agents/L20_From_the_job_to_a_design), [Lesson 23: When a person must say yes](../../Module_3_Designing_agents/L23_When_a_person_must_say_yes)

</details>

### 6. "Never delete data" stands in the system prompt. Safe?

<details>
<summary>A short answer</summary>

No. A sentence in a prompt is a wish. A lock is made of code. If the job needs no deleting, give no delete tool, and a key that can only read. If it must delete: a check in code, a person, a backup. Then try to break it. Watch for a tool that can send any command: that is a delete button.

To read more: [Lesson 16: The model proposes, the harness decides](../../Module_2_One_reliable_agent/L16_The_model_proposes_the_harness_decides)

</details>

### 7. Name the design patterns for agents, with one use for each.

<details>
<summary>A short answer</summary>

Chaining: fixed steps in a row. Routing: different kinds of letters, each with its own rules. Parallelization: two lookups that don't need each other. Orchestrator and workers: a letter that fits no tray, split after reading. Evaluator and optimizer: write, judge, write again, with a limit. An agent loop: when the next step depends on the last result. Plan and execute: long work where the order matters. Human in the loop: an expensive action waits for a yes. And none of them, if one good prompt passes your tests.

To read more: [Lesson 21: Patterns with a fixed path](../../Module_3_Designing_agents/L21_Patterns_with_a_fixed_path), [Lesson 22: Patterns with an open path](../../Module_3_Designing_agents/L22_Patterns_with_an_open_path), [Lesson 23: When a person must say yes](../../Module_3_Designing_agents/L23_When_a_person_must_say_yes)

</details>

### 8. ReAct, or plan and execute?

<details>
<summary>A short answer</summary>

ReAct decides after each step and reacts to a surprise. Plan and execute writes the steps first, so a person can read the plan before anything happens, but a plan can get old. Search with surprises: ReAct. Long work where order matters: a plan. Same steps every time: neither, a chain is enough.

To read more: [Lesson 22: Patterns with an open path](../../Module_3_Designing_agents/L22_Patterns_with_an_open_path)

</details>

### 9. Orchestrator and workers, or parallelization: what is the difference?

<details>
<summary>A short answer</summary>

Who splits the work, and when. In parallelization your code has fixed the parts before the letter comes. With an orchestrator, a model reads the letter and then writes the jobs, so the number is open and code sets a limit.

To read more: [Lesson 21: Patterns with a fixed path](../../Module_3_Designing_agents/L21_Patterns_with_a_fixed_path), [Lesson 22: Patterns with an open path](../../Module_3_Designing_agents/L22_Patterns_with_an_open_path)

</details>

### 10. A worker brings a Moon lamp. Ana needs a Desk lamp. Why?

In an orchestrator and workers setup, the lead sends a worker to look for a new lamp for Ana, a customer. He brings back the wrong one.

<details>
<summary>A short answer</summary>

His job note only said "a new lamp". A worker sees what your code hands him, and nothing else: not the letter, not the talk. So put all he needs into the note.

</details>

### 11. Support mail: billing, technical, complaints. Which pattern?

<details>
<summary>A short answer</summary>

Routing, because these letters need different rules and tools. A model reads the letter and fills a small form: which tray, and are you sure? Not sure: a person. Ask if one letter can hold two problems: then two forms, one answer. Test the sorter alone, with letters where you know the right tray, because "sure" is only the model's own word. Count for each tray, and measure the end too: is the case solved?

To read more: [Lesson 21: Patterns with a fixed path](../../Module_3_Designing_agents/L21_Patterns_with_a_fixed_path), [Lesson 59: What can ten numbers say?](../../Module_8_Prove_it_run_it/L59_What_can_ten_numbers_say)

</details>

### 12. Five steps, each 95% right. So the system is 95% right?

<details>
<summary>A short answer</summary>

No. If the errors don't influence each other, it is about 77 percent. With a perfect check after each step and one new try, about 99, but only on paper. So use fewer steps, put a gate where mistakes are expensive, and measure the end of the chain.

To read more: [Lesson 11: When is the agent finished?](../../Module_2_One_reliable_agent/L11_When_is_the_agent_finished), [Lesson 21: Patterns with a fixed path](../../Module_3_Designing_agents/L21_Patterns_with_a_fixed_path)

</details>

### 13. How does function calling work? Who runs the function?

<details>
<summary>A short answer</summary>

Your code runs it. Your code sends the question and the tool labels. The model writes a request, such as get_order for A17. Your code checks that it is valid and allowed, asks the shop system, and calls the model again with the result, under the same call ID. Then the model writes the answer. So that is two model calls and one tool call.

To read more: [Lesson 9: How does text become action?](../../Module_1_Foundations/L09_How_does_text_become_action)

</details>

### 14. Strict output guarantees valid JSON. So the arguments are right?

<details>
<summary>A short answer</summary>

No. Perfect JSON can hold a wrong value, such as an order that doesn't exist. Ask four things in code: Is it complete? Can it exist (no April 31)? Is it true here (ask the shop system)? Is it allowed (is it this customer's own order)? And let the form say "unknown", so that the model has an honest way out.

To read more: [Lesson 2: What can the model really do?](../../Module_1_Foundations/L02_What_can_the_model_really_do), [Lesson 27: How to never pay twice](../../Module_4_Tools_and_connections/L27_How_to_never_pay_twice)

</details>

### 15. What makes a good tool? Repair this one.

The tool to repair: one tool for two jobs, the label "Returns parcel information.", 8 result fields, and the error "Error 404".

<details>
<summary>A short answer</summary>

One job, and a label that says when to use it. Repair: two tools instead of one (get parcel status, report parcel), a clear label, 2 result fields instead of 8, and an error that says what to do next, such as "No parcel A71. Ask for the number." The model can still send a wrong word, so the function checks it again.

To read more: [Lesson 25: Good tools](../../Module_4_Tools_and_connections/L25_Good_tools)

</details>

### 16. This firm has no API, only a web page. May the agent click?

<details>
<summary>A short answer</summary>

Only if there is no better way. First ask for an API, an MCP server or a daily file. Clicking is slow and buttons move. If it must click: its own machine, a list of allowed pages, no saved password or card, and a person does the click that costs money. A text on the page can give the agent orders.

To read more: [Lesson 30: Agents that see, click and speak](../../Module_4_Tools_and_connections/L30_Agents_that_see_click_and_speak)

</details>

### 17. One agent has 45 tools and picks the wrong one. Redesign it.

<details>
<summary>A short answer</summary>

First measure which tools it mixes up, on real questions where you know the right tool. Then repair that pair: clearer labels, or join tools that do the same. Tools that have nothing to do with this case stay out of the context. Then run the same questions again. Splitting into several agents comes last, only when a test shows that one is not enough: before that, it only moves the problem, because somebody must pick the right agent.

</details>

### 18. One tool for everything: do(action, data). Better?

<details>
<summary>A short answer</summary>

No. The choice has only moved into the arguments. The model still has to choose, and now with less help from labels.

To read more: [Lesson 25: Good tools](../../Module_4_Tools_and_connections/L25_Good_tools)

</details>

### 19. The payment tool timed out. Did the payment happen? What now?

<details>
<summary>A short answer</summary>

Unknown. Perhaps the request got lost, perhaps only the answer: the agent sees the same thing. So ask if the payment service supports idempotency keys (one fixed ID for this one payment). Then, in this order:

- Before the first try: save that key in our own book
- No answer? Look first: is there a payment?
- None? Repeat, with the same key
- Wait longer each time, and stop after a few tries
- Still unknown: say so honestly, a person takes over

To read more: [Lesson 27: How to never pay twice](../../Module_4_Tools_and_connections/L27_How_to_never_pay_twice)

</details>

### 20. This bank knows no such keys. And now?

Your payment tool timed out, and the bank offers no idempotency keys.

<details>
<summary>A short answer</summary>

Then the code does not repeat the payment by itself. It looks if there is a payment, waits and looks again, and then a person decides. Slower, and honest.

</details>

### 21. Rewrite issue_refund, so that an agent can use it safely.

The tool: issue_refund with customer_id, order_id and amount, and the label "Refund a customer. NEVER more than 50 dollars!!!"

<details>
<summary>A short answer</summary>

The model may ask for a refund, but not decide it. Take away what it can get wrong: the amount comes from the shop system, the customer from the login (and the order must be theirs), the key from your own book, and "never more than 50 dollars" becomes a rule in code, with the owner deciding above it. The model gives only the order and a reason from a short list. It hears one of three answers: refunded, refused or unknown.

To read more: [Lesson 27: How to never pay twice](../../Module_4_Tools_and_connections/L27_How_to_never_pay_twice)

</details>

### 22. Now be the thief. How would you trick this tool?

About the refund tool that you just rewrote.

<details>
<summary>A short answer</summary>

Claim a higher price: there is no box for an amount. Name another customer's order: it must belong to the login. Many small refunds: added up per customer, 50 dollars in 30 days. Click three times: one wish, one key, one refund. Still open: is it really this person, and did the lamp come back?

</details>

### 23. Sam got 40 dollars back. Now he wants 12 more. Who decides?

In this shop, the agent may pay back up to 50 dollars for each customer in 30 days without a person. Sam got his 40 dollars this week.

<details>
<summary>A short answer</summary>

A person, even for 12 dollars. 40 plus 12 is 52, and the limit counts everything in 30 days, not each refund alone.

</details>

## What this shows, and what it doesn't

These are practice questions that we wrote, not a list from any company. Each interview is different, and a good answer also uses what you have really built.

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../README.md)</sub>
