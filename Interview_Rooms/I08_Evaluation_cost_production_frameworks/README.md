# Interview room 8: Evaluation, cost, production, frameworks

- **You will practice:** 32 interview questions, each answered aloud before you read ours.
- **Time:** about 50 minutes
- **You need:** nothing to install. Use this page as a test when you have finished the lessons it belongs to.

## How to use this page

Read a question. Say your answer aloud. Only then open the fold and compare. Ours is one good short answer, not the only one.
Stella is the agent of the lamp shop in this course. In a real interview, say "a support agent from a course I did".
Numbers come from the examples of the lessons.

## Questions

### 1. How do you evaluate an agent?

<details>
<summary>A short answer</summary>

Result, way, price:

- A fixed set of real cases, and what must be true at the end
- Result: is the money really back?
- Way and price: looked up before paying? How many steps?
- Several times, before and after each change

To read more: [Lesson 57: How do you know your agent works?](../../Module_8_Prove_it_run_it/L57_How_do_you_know_your_agent_works)

</details>

### 2. You have no test data. Where do you start?

<details>
<summary>A short answer</summary>

With 20 real cases this week, from old letters, complaints and the people who do the job. Two people grade the same run; if they disagree, the case isn't clear yet. Each new failure becomes a case. A model can write variations later, but it can't give you the right answers.

To read more: [Lesson 57: How do you know your agent works?](../../Module_8_Prove_it_run_it/L57_How_do_you_know_your_agent_works)

</details>

### 3. A model grades your agent's answers. When do you trust it?

<details>
<summary>A short answer</summary>

When it has been tested against people, and only where code can't decide. Let people grade about 50 answers and compare, above all how many bad ones it catches. A stamp that always says pass can still agree most of the time. Judges can like long answers, the first place, or their own style. Give the judge one clear question, pass or fail, and the rule page beside it.

To read more: [Lesson 58: Can a model give grades?](../../Module_8_Prove_it_run_it/L58_Can_a_model_give_grades)

</details>

### 4. Which numbers for the search, and which for the answer?

<details>
<summary>A short answer</summary>

Separate numbers, because each half can break alone. Search: recall (how much of what fits was found), precision (how much of what was found is useful), MRR or nDCG (is the good page in front). Answer: faithfulness (does the page say so), correctness (is it true), relevance (does it fit the question).

To read more: [Lesson 34: How good is the search?](../../Module_5_Knowledge/L34_How_good_is_the_search), [Lesson 36: The answer is wrong](../../Module_5_Knowledge/L36_The_answer_is_wrong)

</details>

### 5. "The warranty is 1 year." And the page says exactly that. Faithful? Correct?

<details>
<summary>A short answer</summary>

Faithful: yes, the page says it. Correct: no, if the page is an old copy. One single number can't show which half to repair.

</details>

### 6. The final answer is correct. So the run passed?

<details>
<summary>A short answer</summary>

Not always. A right answer on a forbidden way is a failed run, such as a refund paid without looking at the account. Check the steps that matter, not every step.

To read more: [Lesson 57: How do you know your agent works?](../../Module_8_Prove_it_run_it/L57_How_do_you_know_your_agent_works)

</details>

### 7. How do you test a whole conversation of ten turns?

<details>
<summary>A short answer</summary>

Let a second model play the customer, with a goal and a character. Check the end: is the refund in the book, and was it allowed? Run each talk several times in a test shop, with no real payments. Compare with real talks.

To read more: [Lesson 59: What can ten numbers say?](../../Module_8_Prove_it_run_it/L59_What_can_ten_numbers_say)

</details>

### 8. What are traces and spans?

<details>
<summary>A short answer</summary>

A trace is the record of one whole run. A span is one timed part of it, and spans can hold spans, so it is a tree: the run, the model calls, the tools. OpenTelemetry is an open standard for this.

To read more: [Lesson 60: What wakes you at night?](../../Module_8_Prove_it_run_it/L60_What_wakes_you_at_night)

</details>

### 9. Your server monitoring is green. Why is that not enough?

<details>
<summary>A short answer</summary>

A healthy server can hide a sick agent: the search says ok but finds nothing, the reply is sent but only says a colleague will answer. So measure behavior too, such as solved cases.

To read more: [Lesson 60: What wakes you at night?](../../Module_8_Prove_it_run_it/L60_What_wakes_you_at_night)

</details>

### 10. What do you alert on? Which of these three may ring at night?

Three possible alarms. One: a tool call fails, and the second try works. Two: the cost of a case is up 5 percent this week. Three: five cases in a row go to a person. Normally, one case in ten goes to a person.

<details>
<summary>A short answer</summary>

Only number three:

- Five in a row to a person: by chance, that is 1 in 100,000 (if the cases don't influence each other)
- Cost up 5 percent: that waits for the morning
- A try that was repaired: count it, don't ring

The rule: ring only if customers are hurt now, and somebody can do something now.

To read more: [Lesson 60: What wakes you at night?](../../Module_8_Prove_it_run_it/L60_What_wakes_you_at_night)

</details>

### 11. No alarm, no error. But the answers get a little worse each week. How do you notice?

<details>
<summary>A short answer</summary>

Look even when nothing rings: grade a fresh sample of real talks each week, watch complaints and repeat questions, and look at each group on its own. If the line falls, ask what changed, and turn bad talks into test cases.

To read more: [Lesson 57: How do you know your agent works?](../../Module_8_Prove_it_run_it/L57_How_do_you_know_your_agent_works), [Lesson 59: What can ten numbers say?](../../Module_8_Prove_it_run_it/L59_What_can_ten_numbers_say)

</details>

### 12. Traces hold addresses, even illnesses. How do you handle that?

<details>
<summary>A short answer</summary>

Mask before storing. Keep texts apart, with few readers and an end date. Often a number is enough, such as "0 pages found". Decide after the run what to keep, so that the bad runs are not thrown away by chance.

To read more: [Lesson 60: What wakes you at night?](../../Module_8_Prove_it_run_it/L60_What_wakes_you_at_night)

</details>

### 13. Can you read the model's reasoning, to learn why it did that?

<details>
<summary>A short answer</summary>

Not reliably. It is a clue, not a proof. Test the reason instead: run the same step again with one thing changed, many times, and see if the result changes.

To read more: [Lesson 60: What wakes you at night?](../../Module_8_Prove_it_run_it/L60_What_wakes_you_at_night)

</details>

### 14. Where does the money go in an agent run?

<details>
<summary>A short answer</summary>

Mostly into reading. The model keeps nothing between calls, so each step reads the whole context again, and cost grows faster than the number of steps. Also on the bill: repeats, judges and the person who helps.

To read more: [Lesson 61: What does a solved case cost?](../../Module_8_Prove_it_run_it/L61_What_does_a_solved_case_cost)

</details>

### 15. Cost must fall by 60 percent, with the same quality. Your plan?

<details>
<summary>A short answer</summary>

Ask: 60 percent of what? Measure which step costs most. First what doesn't touch the answers: stable text first for the cache, shorter tool results and texts. Run all test cases after each change, and undo a change that turns one red. Night work in a batch. A smaller model last.

To read more: [Lesson 61: What does a solved case cost?](../../Module_8_Prove_it_run_it/L61_What_does_a_solved_case_cost)

</details>

### 16. A smaller model costs a tenth. So the system gets cheaper?

<details>
<summary>A short answer</summary>

Not always. If it sends even a few more cases to a person, their cost can eat the whole saving. Compare the price of a solved case, people included. With 3 dollars for each case that a person solves, 2 more cases in 100 add 6 cents to every case. That can be more than the model costs.

To read more: [Lesson 61: What does a solved case cost?](../../Module_8_Prove_it_run_it/L61_What_does_a_solved_case_cost)

</details>

### 17. Your agent takes 40 seconds. Make it faster. And make it feel faster.

<details>
<summary>A short answer</summary>

Measure first: where do the 40 seconds go? Then run lookups that don't need each other at the same time, give simple checks to code and not to a second model, and make the slowest part faster. Measure again after each change. To make it feel faster, show a first line early, such as "I'm looking up your order", and send the answer sentence by sentence. If it takes minutes, save the job and write when it is done.

To read more: [Lesson 63: The answer arrives while it is written](../../Module_8_Prove_it_run_it/L63_The_answer_arrives_while_it_is_written)

</details>

### 18. Where do you begin?

This is the trace for question 17, one slow run of 40 seconds: the model (5 calls) 12 s, look-up A 9 s, look-up B 6 s, look-up C 5 s, and a second model that checks if a form is complete 8 s. The lookups run one after the other, and none needs the other two.

<details>
<summary>A short answer</summary>

Run the three lookups at the same time: you wait only for the longest one (29 seconds). Let code check the form (21). Make look-up A twice as fast (18): that saves only 3 seconds, because now B is the longest. So measure again after each change.

To read more: [Lesson 63: The answer arrives while it is written](../../Module_8_Prove_it_run_it/L63_The_answer_arrives_while_it_is_written)

</details>

### 19. What is semantic caching, and what is its danger?

<details>
<summary>A short answer</summary>

A store that gives an old answer when a new question is similar enough. The danger: similar is not the same (unused lamp and used lamp). No personal answers and no actions in it, only rules that are the same for all, with an end date.

To read more: [Lesson 61: What does a solved case cost?](../../Module_8_Prove_it_run_it/L61_What_does_a_solved_case_cost)

</details>

### 20. The server stops at step 14 of 20. What happens?

<details>
<summary>A short answer</summary>

The work goes on if each step is saved outside the program. For a payment: write "I will pay, with this key" before the call. After the crash, the next worker sees the open line, asks the bank with the same key, and the money is not paid twice.

To read more: [Lesson 64: The power goes out at step 14](../../Module_8_Prove_it_run_it/L64_The_power_goes_out_at_step_14)

</details>

### 21. So you promise me that each step runs exactly once?

This follows question 20.

<details>
<summary>A short answer</summary>

No. A step can run twice. The money goes out once because the bank knows the key. Some services forget keys, so for an open line, look before you pay. Test it: stop the program right after the payment.

To read more: [Lesson 64: The power goes out at step 14](../../Module_8_Prove_it_run_it/L64_The_power_goes_out_at_step_14)

</details>

### 22. Your model provider is down for an hour. What now?

<details>
<summary>A short answer</summary>

Try again a few times with growing pauses. Then stop knocking for a while. Then a second model from another provider, tested before, with the same limits. If there is none, say so honestly, keep the case and write later.

To read more: [Lesson 64: The power goes out at step 14](../../Module_8_Prove_it_run_it/L64_The_power_goes_out_at_step_14)

</details>

### 23. How do you release a new prompt, or a new model?

<details>
<summary>A short answer</summary>

Small first, with a way back. One version number for everything (prompt, tools, model, index, code). The same test cases, several tries. A shadow run that serves nobody. Then 5 of 100 customers, compared on the same day. Then more, or back.

To read more: [Lesson 65: A calm release](../../Module_8_Prove_it_run_it/L65_A_calm_release)

</details>

### 24. In the shadow run, a customer asks for his 40 dollars. What must not happen?

A shadow run: the new version works on copies of real questions, and nobody gets its answers.

<details>
<summary>A short answer</summary>

It must not really pay. In the shadow, each action is blocked or only played, and you write down what it wanted to do.

</details>

### 25. You roll back the prompt. Is all as it was yesterday?

<details>
<summary>A short answer</summary>

No. Going back changes the version, not the world. Other parts may have changed (a renamed tool), sent and paid things stay, cards in memory stay, and open cases may need the version they began with. So put the whole version back, not only the prompt, and repair each of the other things on its own.

To read more: [Lesson 65: A calm release](../../Module_8_Prove_it_run_it/L65_A_calm_release)

</details>

### 26. The WHOLE version is back. Yesterday 90 cases solved, now 83. Why?

After a bad release, you put the whole tested version back: prompt, tools, model, code. You run the same 100 test cases as yesterday.

<details>
<summary>A short answer</summary>

The version said model "latest", and that name had moved to a newer model. Write the full, fixed model name.

To read more: [Lesson 66: Practice 7: Stella got worse overnight](../../Module_8_Prove_it_run_it/L66_Practice_7_Stella_got_worse_overnight)

</details>

### 27. The demo works. What is missing before real customers?

<details>
<summary>A short answer</summary>

Ask who will use it and what it may change. Then: tests with a release gate, attacks included; a door with login, rights and limits; saved work and keys for actions; traces and an alarm that rings when customers are hurt; a small start with a tested way back; and a person for the hard cases. If there are only two weeks, leave out the power to act, not the tests: at first the agent only suggests, and people send.

To read more: [Lesson 62: Put Stella online](../../Module_8_Prove_it_run_it/L62_Put_Stella_online), [Lesson 63: The answer arrives while it is written](../../Module_8_Prove_it_run_it/L63_The_answer_arrives_while_it_is_written)

</details>

### 28. What are the building blocks in LangGraph, and in ADK?

<details>
<summary>A short answer</summary>

Mostly the same things with other names. A ready agent: create_agent, or Agent. Your own path: StateGraph, or Workflow. A conversation: a thread, or a session. Saved by: a checkpointer, or a session service. Your code steps in through a middleware hook, or a callback. ADK is not only for Gemini.

To read more: [Lesson 67: LangGraph or ADK?](../../Module_8_Prove_it_run_it/L67_LangGraph_or_ADK)

</details>

### 29. LangGraph or ADK for our project: which one, and why?

<details>
<summary>A short answer</summary>

Ask first: which language does the team write, where must it run, how long may a case wait? Then test the hardest point (such as a pause for a person's yes) in both, with your versions. If both pass, take the one your team knows. If you know a real difference, name your source.

To read more: [Lesson 67: LangGraph or ADK?](../../Module_8_Prove_it_run_it/L67_LangGraph_or_ADK)

</details>

### 30. A refund needs a person's yes. How do you build that, in both?

<details>
<summary>A short answer</summary>

The same three moves: pause, save, continue. LangGraph: interrupt inside the node or tool, saved by a checkpointer under a thread ID, continued with a resume command; the node starts again at line one, so no payment may stand above the question. ADK: a confirmation on the tool, saved in the session; only after the yes does the tool start. If the yes can take days, the state must lie in a database, in both. Careful: ADK's documentation says that tool confirmation doesn't support its database sessions. There, draw the pause as a question node, with the payment in the node behind it, and test it with your version. In both: show the exact action, check who says yes and if she may, look again just before you pay if it is still unpaid, and silence is never a yes.

To read more: [Lesson 23: When a person must say yes](../../Module_3_Designing_agents/L23_When_a_person_must_say_yes), [Lesson 53: What may you do?](../../Module_7_Trust/L53_What_may_you_do)

</details>

### 31. Explain your agent without naming a framework.

<details>
<summary>A short answer</summary>

A model reads the case and proposes one step. Our code checks it, the shop system does it, and the result goes back. It repeats until the goal is reached, a limit is hit or a person takes over, and we save after each step. We use a framework because saving, streaming and traces come ready. The rules and tests stay in our files.

To read more: [Lesson 67: LangGraph or ADK?](../../Module_8_Prove_it_run_it/L67_LangGraph_or_ADK)

</details>

### 32. "Nice demo. May I pull the plug?" What do you say now?

<details>
<summary>A short answer</summary>

Yes, please, right after the payment. Then show that the refund book has one line, not two, and that the trace shows who went on. Don't hope that it works. Show it.

</details>

## What this shows, and what it doesn't

These are practice questions that we wrote, not a list from any company. Each interview is different, and a good answer also uses what you have really built.

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../README.md)</sub>
