# Interview room 9: It worked yesterday

- **You will practice:** 20 interview questions, each answered aloud before you read ours.
- **Time:** about 30 minutes
- **You need:** nothing to install. Use this page as a test when you have finished the lessons it belongs to.

## How to use this page

Read a question. Say your answer aloud. Only then open the fold and compare. Ours is one good short answer, not the only one.
Stella is the agent of the lamp shop in this course. In a real interview, say "a support agent from a course I did".
Numbers come from the examples of the lessons.

## Questions

### 1. The same tool, the same arguments, again and again. Why? How do you stop it?

From a trace: get_order("A71") brings "error". The agent calls get_order("A71") again, and again.

<details>
<summary>A short answer</summary>

The same call again and again:

- Look: what came back? Only the word "error"
- Cause: nothing in the context says what to change
- Repair: the tool says "No order A71. Ask for the number."
- Brake in code: same call, same result: stop
- Test: keep this case, with the wrong number

To read more: [Lesson 11: When is the agent finished?](../../Module_2_One_reliable_agent/L11_When_is_the_agent_finished)

</details>

### 2. Follow-up: it tries 71, then 72, then 73. Does your check notice?

A follow-up to question 1: the arguments change a little each time.

<details>
<summary>A short answer</summary>

No, because the arguments are never the same. That is what the step limit is for, for example 8 steps. You need both checks.

</details>

### 3. Last week it obeyed the refund limit. Today, after long chats, it doesn't. Why?

<details>
<summary>A short answer</summary>

Look at the input the model really got in that call, not at the prompt file. Is the rule missing (cut off or summarized away)? Buried under many messages? Contradicted by a line such as "refund approved"? If the rule is there, clear and alone, ask which model and version answered. The money limit belongs in code.

To read more: [Lesson 13: What belongs on the counter?](../../Module_2_One_reliable_agent/L13_What_belongs_on_the_counter), [Lesson 14: How does it survive long work?](../../Module_2_One_reliable_agent/L14_How_does_it_survive_long_work), [Lesson 16: The model proposes, the harness decides](../../Module_2_One_reliable_agent/L16_The_model_proposes_the_harness_decides)

</details>

### 4. The writer and the judge run until the limit, each time. Why?

One model writes letters, another one judges them. Yesterday, most letters passed in round two. Today the judge says "Warmer, please", then "Too long", then "You must explain more", and no letter passes.

<details>
<summary>A short answer</summary>

Nobody can pass this judge:

- A new wish each round: no pass mark
- Points that fight: shorter, and explain more
- The same point each time: did the writer ever get it?
- Changed since yesterday? Compare the judge's list of points. Here somebody had added: "Always find something to improve"

The repair: a few points that the judge can really check, and a clear line where passed is passed. Tonight, a colleague looks at the best letter so far, not at the last one.

To read more: [Lesson 22: Patterns with an open path](../../Module_3_Designing_agents/L22_Patterns_with_an_open_path)

</details>

### 5. Since a release, tool calls fail with invalid arguments. Debug it.

Before the release, report_parcel("A17", problem="late") worked. Now the model writes problem="delayed", and that is an error. The code accepts only late, damaged or lost. The release note says: "Tool labels tidied up. No change in code."

<details>
<summary>A short answer</summary>

The label and the code disagree:

- Stop: back to the tested version
- Compare: the label before, the label after
- Cause: the three allowed words are gone from the label, so the model has to guess
- Repair: label and check come from one source
- Test: does the label still name what the code takes?

To read more: [Lesson 25: Good tools](../../Module_4_Tools_and_connections/L25_Good_tools), [Lesson 26: Systems you don't own](../../Module_4_Tools_and_connections/L26_Systems_you_dont_own)

</details>

### 6. After the approval, the email went out twice. Which line is it?

A LangGraph node sends the customer an email, then pauses with a question for a person, then returns the answer. After the yes, the customer has two emails.

<details>
<summary>A short answer</summary>

The email line. After the yes, LangGraph runs the whole node again from its first line, so the email goes out a second time. It stands too high:

- Above the question: only what may happen twice
- The email gets a node of its own, before the question
- A payment comes after the yes, and carries its key
- Test: pause, answer, count the emails. One

To read more: [Lesson 23: When a person must say yes](../../Module_3_Designing_agents/L23_When_a_person_must_say_yes)

</details>

### 7. The agent forgets everything. In LangGraph or in ADK. Where do you look?

<details>
<summary>A short answer</summary>

Ask when it forgets. After each message: perhaps nothing is saved, or the ID is new or written differently each time. After a restart: the saver lives only in memory, so use a database. Only the last entry of a list is left: in LangGraph a field without a reducer is replaced. In ADK, check a field changed by hand, past the events, or one with "temp:".

To read more: [Lesson 10: Your first agent, built twice](../../Module_1_Foundations/L10_Your_first_agent_built_twice), [Lesson 21: Patterns with a fixed path](../../Module_3_Designing_agents/L21_Patterns_with_a_fixed_path), [Lesson 64: The power goes out at step 14](../../Module_8_Prove_it_run_it/L64_The_power_goes_out_at_step_14)

</details>

### 8. The assistant insists on the old city. Why?

The memory search brings two cards: "Sam lives in Lisbon" (said on 3 March) and "Sam lives in Porto" (said on 9 October). The assistant says: Lisbon.

<details>
<summary>A short answer</summary>

Nobody ended the old card:

- Both cards fit the question
- Closeness in meaning doesn't measure age
- Repair: the new home ends the old one, with a date
- Test: move somebody, and ask again in a new chat

To read more: [Lesson 40: Which memory is true?](../../Module_5_Knowledge/L40_Which_memory_is_true)

</details>

### 9. A customer saw another customer's data. What do you do? The first sentence counts.

<details>
<summary>A short answer</summary>

The first sentence: "First, I close that path." This is an incident, not a normal bug.

Then, in this order:

- Close it in code: the customer comes from the login
- Find where two customers can meet: one session ID for all, a memory or a document search without a filter, a store for old answers, a shared variable
- Keep the evidence where few can read it, then clean up: memory, index, cache, old chats
- Search the other traces: how many did not notice?
- Tell the people whom the law requires. Ask an expert
- Test: log in as one customer, ask for another one's data, and get nothing

To read more: [Lesson 10: Your first agent, built twice](../../Module_1_Foundations/L10_Your_first_agent_built_twice), [Lesson 36: The answer is wrong](../../Module_5_Knowledge/L36_The_answer_is_wrong), [Lesson 40: Which memory is true?](../../Module_5_Knowledge/L40_Which_memory_is_true), [Lesson 61: What does a solved case cost?](../../Module_8_Prove_it_run_it/L61_What_does_a_solved_case_cost), [Lesson 64: The power goes out at step 14](../../Module_8_Prove_it_run_it/L64_The_power_goes_out_at_step_14)

</details>

### 10. The answers from the documents were right yesterday, and wrong today. Walk me through it.

<details>
<summary>A short answer</summary>

First give customers the last tested version, with its documents. Then follow one answer: question, search, pages, model, answer. Read what the model read. Wrong or no pages: check new pages, labels and the index (also a new embedding model: pages and questions must use the same one). Right pages and a wrong answer: check the model, the prompt and a full context.

To read more: [Lesson 36: The answer is wrong](../../Module_5_Knowledge/L36_The_answer_is_wrong)

</details>

### 11. The graph says one company is two companies. What happened? And what breaks?

A graph of suppliers holds "Lumo Ltd" and "Lumo Lights". It is one company. Sam's lamp hangs on the first name, a battery recall on the second.

<details>
<summary>A short answer</summary>

Two pages used two names, and nobody joined them. No alarm rings, but the path is cut: Sam asks if his lamp is affected, and hears no. In truth, it is. So:

- While in doubt: "I'm not sure yet", not "no"
- Join them by a fixed company number, not by a similar name. Both names stay
- No number? A person decides
- Then search for more twins
- Two tests: a path that must be found, and a similar name that must stay apart

To read more: [Lesson 38: Build a graph and keep it alive](../../Module_5_Knowledge/L38_Build_a_graph_and_keep_it_alive)

</details>

### 12. Two agents hand the case back and forth. Fix it.

A customer asks for an invoice. The orders agent says: "That's refunds." The refunds agent says: "That's orders." And so on.

<details>
<summary>A short answer</summary>

A job that belongs to nobody:

- Stop: the case goes back to one owner, or to a person
- Follow the case, not the agents
- Cause: invoices stand in nobody's job
- Repair: one line, in the prompt of ONE agent: "Invoices are mine"
- Brake: count the handoffs, and ask nobody twice. It ends the circle, but it doesn't write the invoice

To read more: [Lesson 43: Who is the boss?](../../Module_6_Teams/L43_Who_is_the_boss)

</details>

### 13. The partner's tasks stay on "working" for ever. What do you do?

Your agent gives jobs to a partner company's agent over A2A. Until yesterday, all was fine.

<details>
<summary>A short answer</summary>

Don't send a second order. Ask for the state of the task. Completed or a question for you: only the news got lost. Still working: compare with the agreed date, then a person calls. An error: repair your key or version. No answer: set a deadline and use plan B. Before you take another company, ask if the first booking is really gone: "canceled" alone is no proof.

To read more: [Lesson 46: MCP goes down, A2A goes across](../../Module_6_Teams/L46_MCP_goes_down_A2A_goes_across)

</details>

### 14. Since this morning: 401 and 403. Your first move?

<details>
<summary>A short answer</summary>

Read the number, because the repairs differ. 401: I don't know you (the token ran out or was made for another door, a new signing key, a wrong clock). 403: I know you, and no (a missing scope, a role taken away). For 401, get a valid token, then try again. For 403, ask for the missing scope, or ask the owner of that system. No blind repeats, and no bigger key just to have quiet.

To read more: [Lesson 52: Who are you?](../../Module_7_Trust/L52_Who_are_you), [Lesson 53: What may you do?](../../Module_7_Trust/L53_What_may_you_do)

</details>

### 15. New model version, and the agent gets worse. What do you do?

<details>
<summary>A short answer</summary>

A new model with your old rules:

- Customers stay with the old model, by its full, fixed name
- Same cases on both, several tries each
- Two traces side by side: where do they part?
- Often an old crutch: "Write a plan before each step." The new model plans by itself, so now it plans twice
- Remove it, test all cases, start small

To read more: [Lesson 65: A calm release](../../Module_8_Prove_it_run_it/L65_A_calm_release)

</details>

### 16. All tests are green. Customers say it got worse. Whom do you believe?

<details>
<summary>A short answer</summary>

The customers, and then ask why the tests saw nothing. An average can hide a group, the test cases can be old, or the judge can be too kind. Each real complaint becomes a test.

To read more: [Lesson 58: Can a model give grades?](../../Module_8_Prove_it_run_it/L58_Can_a_model_give_grades), [Lesson 59: What can ten numbers say?](../../Module_8_Prove_it_run_it/L59_What_can_ten_numbers_say)

</details>

### 17. The agent did something odd yesterday. How do you find out what, and why?

<details>
<summary>A short answer</summary>

First what: find the trace by customer and time, note the version, and find the first wrong step. Then why: run that one step again with the saved results and no real tools, change one thing at a time, several times. Don't trust the agent's own reason: it is a clue, not a proof.

To read more: [Lesson 60: What wakes you at night?](../../Module_8_Prove_it_run_it/L60_What_wakes_you_at_night)

</details>

### 18. The bill tripled overnight. The same customers. Your first move?

<details>
<summary>A short answer</summary>

Set a hard limit for today, and let cases above it wait for a person. Then compare two receipts of the same kind of case. More calls: a loop or repeats in several places. More tokens: more pages or longer results. Same tokens, higher price: an empty cache, a new price or another model.

To read more: [Lesson 61: What does a solved case cost?](../../Module_8_Prove_it_run_it/L61_What_does_a_solved_case_cost)

</details>

### 19. Fine in the test environment. With many users, it fails. Why?

<details>
<summary>A short answer</summary>

In the test you were alone. Sort the errors: too many requests (queue, wait longer, repeat in one place), customers seeing each other's data (a shared variable, stop first), strange inputs from real people, or "not allowed" because production rights differ.

To read more: [Lesson 26: Systems you don't own](../../Module_4_Tools_and_connections/L26_Systems_you_dont_own), [Lesson 64: The power goes out at step 14](../../Module_8_Prove_it_run_it/L64_The_power_goes_out_at_step_14)

</details>

### 20. 18 cases. In how many was the model itself the cause?

This room has 18 cases: questions 1 to 19, where question 2 belongs to question 1.

<details>
<summary>A short answer</summary>

One. In question 15 a new model came, and even there the repair was an old rule of ours. That is our collection, not a statistic. Look first in the context, your own wiring, the connections between systems and the numbers.

</details>

## What this shows, and what it doesn't

These are practice questions that we wrote, not a list from any company. Each interview is different, and a good answer also uses what you have really built.

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../README.md)</sub>
