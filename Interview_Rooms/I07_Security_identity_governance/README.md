# Interview room 7: Security, identity, governance

- **You will practice:** 22 interview questions, each answered aloud before you read ours.
- **Time:** about 35 minutes
- **You need:** nothing to install. Use this page as a test when you have finished the lessons it belongs to.

## How to use this page

Read a question. Say your answer aloud. Only then open the fold and compare. Ours is one good short answer, not the only one.
Stella is the agent of the lamp shop in this course. In a real interview, say "a support agent from a course I did".
Numbers come from the examples of the lessons.

## Questions

### 1. What is prompt injection? Direct, and indirect?

<details>
<summary>A short answer</summary>

Text that acts like an order:

- It makes a model do what its builder did not want
- Direct: the user types it. Indirect: it hides in a mail
- Why: rules and letter arrive as one row of tokens
- Limit: no known method stops it completely

To read more: [Lesson 49: The letter that gives orders](../../Module_7_Trust/L49_The_letter_that_gives_orders)

</details>

### 2. Your agent reads customer mail. How could a stranger get our data out?

<details>
<summary>A short answer</summary>

If one agent holds private data, reads a stranger's text and has a way out, a mail can carry a hidden order: send me the customer addresses. Nobody has to break anything. Take one of the three away, and this theft stops working. For example, a reader without tools and without customer data reads the mail. It fills in only two fields, order number and problem, and the agent gets this form, not the letter.

To read more: [Lesson 49: The letter that gives orders](../../Module_7_Trust/L49_The_letter_that_gives_orders)

</details>

### 3. The thief: "So I fool your reader. What do I get?"

Your design: a reader without tools reads the mail and fills in only the order number and the problem.

<details>
<summary>A short answer</summary>

What a fooled reader can do:

- A wrong order number: code compares it with the customer
- A wrong problem: Stella asks a silly question
- Fifty customer addresses: the reader never had them, so it can't give them away

</details>

### 4. A second model checks each input. Is injection solved?

<details>
<summary>A short answer</summary>

No. It is one more door. To judge the letter, the second model must read it, and what it reads can talk to it. Such guards miss things, so the money must hang on a rule in code that never reads the letter.

To read more: [Lesson 50: Several doors, not one](../../Module_7_Trust/L50_Several_doors_not_one)

</details>

### 5. Which guardrails do you place, and where?

<details>
<summary>A short answer</summary>

At four places: input, before the tool, after the tool, output. Send one attack through them. The input filter may miss it. Before the tool, code checks who is logged in and how much. After the tool, cover private details in the result. At the output, check what may leave. If a check itself crashes, the action does not happen and a person takes over (fail closed).

To read more: [Lesson 50: Several doors, not one](../../Module_7_Trust/L50_Several_doors_not_one)

</details>

### 6. Your guardrails block good customers, and they complain. What now?

<details>
<summary>A short answer</summary>

Count both mistakes, false alarms and misses, and ask what each costs at each door. At the input, only mark the talk and let the customer in, because more doors follow. Before the money, be strict. Give a way to a person, then attack the doors again.

To read more: [Lesson 50: Several doors, not one](../../Module_7_Trust/L50_Several_doors_not_one)

</details>

### 7. The agent can run code. How do you contain it?

<details>
<summary>A short answer</summary>

A sandbox with limits for files, network, time and memory. An ordinary container shares the kernel with its host, so unknown code gets a stronger box, with a kernel of its own. Close the network and open only a few named addresses. Keys stay outside, and a helper adds them. Throw the box away afterwards.

To read more: [Lesson 51: If your agent runs code](../../Module_7_Trust/L51_If_your_agent_runs_code)

</details>

### 8. The thief: "One address is open? Then I still get your data out."

This follows question 7. Your sandbox may open only one named address.

<details>
<summary>A short answer</summary>

He is right. The data can leave through the allowed address, into his own account there. So check the request too, not only the address: whose key is inside? The box also can't tell you if the result is right.

</details>

### 9. The API key stands only in the system prompt. Any problem?

<details>
<summary>A short answer</summary>

Yes. The key is in the context in each call, and may be in traces, summaries or an answer. Treat it as lost: make a new one and switch off the old one. Then keep keys out of the model: your code takes the key from a vault and returns only the result.

</details>

### 10. Authentication, authorization: what is the difference for an agent?

<details>
<summary>A short answer</summary>

Authentication: who are you (failure: 401). Authorization: what may you do (403). With an agent you ask twice, for the agent and for the person it acts for. If the person may not see a list, the agent may not show it to them.

To read more: [Lesson 52: Who are you?](../../Module_7_Trust/L52_Who_are_you), [Lesson 53: What may you do?](../../Module_7_Trust/L53_What_may_you_do), [Lesson 54: Who acts for whom?](../../Module_7_Trust/L54_Who_acts_for_whom)

</details>

### 11. The agent acts for a user. How do you stop it reading what that user can't?

<details>
<summary>A short answer</summary>

The agent gets at most the user's rights, and the check stands at the data. The user logs in and allows it. The agent gets a small pass (a token): for this user, only reading, only here, short time. The server asks whose order it is, and refuses another customer's. In a search, filter by the user's rights before the model reads.

To read more: [Lesson 36: The answer is wrong](../../Module_5_Knowledge/L36_The_answer_is_wrong), [Lesson 53: What may you do?](../../Module_7_Trust/L53_What_may_you_do)

</details>

### 12. How does authorization work for a remote MCP server?

<details>
<summary>A short answer</summary>

The MCP server only checks tokens from a login server it trusts. A call without a token gets 401 and a hint where to log in. The user logs in there, the client names the server it wants and uses PKCE (so that only this client can use the login code), and calls again with the token. The server checks: signed, still valid, made for me, right scope. Missing scope: 403. An API key is a weaker answer: it doesn't say for whom you act, and often it has no end.

To read more: [Lesson 52: Who are you?](../../Module_7_Trust/L52_Who_are_you), [Lesson 53: What may you do?](../../Module_7_Trust/L53_What_may_you_do)

</details>

### 13. Why not pass the user's token straight on to the next API?

<details>
<summary>A short answer</summary>

Because it was made for one door, which means one server:

- MCP forbids it: the token was made for the first door
- Who accepts it anyway, may accept others, too
- Whoever sees it on the way can use it at the first door
- The log would name the wrong one

Instead, the server shows the token to the login server, proves who it is itself, and gets a new one for the next door. The user's name stays on it. That is a token exchange.

To read more: [Lesson 54: Who acts for whom?](../../Module_7_Trust/L54_Who_acts_for_whom)

</details>

### 14. The thief: "So after an exchange, the rights are always smaller?"

This follows question 13: a server exchanges a user's token for a new one, for the next server.

<details>
<summary>A short answer</summary>

No. Only if the login server has a rule for it. Without the rule, a token for reading can go in, and a token for writing can come out. So write the rule and test it.

</details>

### 15. What does governance of agents mean in practice?

<details>
<summary>A short answer</summary>

For each agent, five answers: who owns it (one name), what it may do, who approved it and for which version, what it did (a protected record), and how to stop it (one tested switch). A policy document alone stops no refund.

To read more: [Lesson 55: Who answers when an agent is wrong?](../../Module_7_Trust/L55_Who_answers_when_an_agent_is_wrong)

</details>

### 16. What could your last agent write to? Who approved that list?

<details>
<summary>A short answer</summary>

Name real things from your last project, even a small exercise. For Stella: money up to 50 dollars per customer in 30 days, planned memory fields, a parts order that she only prepares, and no tool to delete accounts. Approved by name, for one version, and checked again later. A right nobody uses is taken away.

To read more: [Lesson 16: The model proposes, the harness decides](../../Module_2_One_reliable_agent/L16_The_model_proposes_the_harness_decides), [Lesson 55: Who answers when an agent is wrong?](../../Module_7_Trust/L55_Who_answers_when_an_agent_is_wrong)

</details>

### 17. A person approves each action. So accountability is solved?

<details>
<summary>A short answer</summary>

No. A click is one safety step, and the company stays responsible. A click counts when there are few questions, only where it hurts, with the exact action and the evidence, time and the right to say no. And count how often the answer is no.

To read more: [Lesson 23: When a person must say yes](../../Module_3_Designing_agents/L23_When_a_person_must_say_yes)

</details>

### 18. The auditor: "This clerk hasn't said no for months. Good news?"

A clerk says yes or no to actions that your agent proposes.

<details>
<summary>A short answer</summary>

You can't tell yet. Perhaps the agent is good, perhaps nobody reads. Let somebody else check a few approved cases again, slowly.

</details>

### 19. Three months ago, your agent refused a customer. Why?

<details>
<summary>A short answer</summary>

Don't ask the agent: it would write a new story. Open the record that your code wrote then: who acted and which version, for whom, what was asked, the evidence, and which rule decided. If a model decided, you can show only what went in and out.

To read more: [Lesson 55: Who answers when an agent is wrong?](../../Module_7_Trust/L55_Who_answers_when_an_agent_is_wrong)

</details>

### 20. Which laws and frameworks matter for an agent?

<details>
<summary>A short answer</summary>

With each name, say what you can show. EU AI Act: do people know they talk to an AI? GDPR and India's DPDP Act: what happens to personal data? NIST AI RMF and ISO 42001 (these two are not laws): who is in charge of risks? OWASP lists: which dangers are known, and your tests for them. The purpose decides the risk level. This is not legal advice, so check the dates and ask a lawyer.

To read more: [Lesson 55: Who answers when an agent is wrong?](../../Module_7_Trust/L55_Who_answers_when_an_agent_is_wrong)

</details>

### 21. Fifty agents. How do you govern them without killing the speed?

<details>
<summary>A short answer</summary>

Build one good road and make it the easy one: one shared entry point to models and tools for all agents, with a register of agents and their owners, and login and logs ready made. Simple rules as code: no owner, no start; tests red, no new version. People look only at the risky cases. If this entry point is down, actions stop, so run more than one copy of it.

To read more: [Lesson 55: Who answers when an agent is wrong?](../../Module_7_Trust/L55_Who_answers_when_an_agent_is_wrong)

</details>

### 22. "Is your agent secure?" Say it again. No big words.

<details>
<summary>A short answer</summary>

"I can't promise it. But I know its limits.":

- Money: a limit for each customer, and for each day
- Data: only this customer's orders, with a pass that ends after five minutes
- Mails: the agent gets a form with two fields, not the stranger's letter
- And if I'm wrong: a record, and a switch

</details>

## What this shows, and what it doesn't

These are practice questions that we wrote, not a list from any company. Each interview is different, and a good answer also uses what you have really built.

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../README.md)</sub>
