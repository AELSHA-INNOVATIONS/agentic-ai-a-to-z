# Interview room 10: System design 1: bank and hospital

- **You will practice:** 23 interview questions, each answered aloud before you read ours.
- **Time:** about 35 minutes
- **You need:** nothing to install. Use this page as a test when you have finished the lessons it belongs to.

## How to use this page

Read a question. Say your answer aloud. Only then open the fold and compare. Ours is one good short answer, not the only one.
Stella is the agent of the lamp shop in this course. In a real interview, say "a support agent from a course I did".
Numbers come from the examples of the lessons.

## Questions

### 1. Bank, minute 0. What do you ask before you draw?

The task for questions 1 to 12: customers write to our bank "I was charged twice". Design an agent that handles these refund requests.

<details>
<summary>A short answer</summary>

Which requests does it get? (In the example: only "charged twice", in the app.) How do we know who is writing? (The login.) What may it pay alone? (Up to 100 dollars, above that a clerk.) What have people decided before? (200 old cases, your first test.)

To read more: [Lesson 19: From "we need an agent" to a clear job](../../Module_3_Designing_agents/L19_From_we_need_an_agent_to_a_clear_job)

</details>

### 2. Minute 5. Which numbers show that it works?

<details>
<summary>A short answer</summary>

Two ways to be wrong, two counts:

- Paid, but nothing was booked twice: 0
- Refused, but the customer was right: count it, too
- 200 old cases: at least 190 decided like people did. That is my proposal, and the bank must agree
- How many go to a clerk, and what does a case cost?

To read more: [Lesson 19: From "we need an agent" to a clear job](../../Module_3_Designing_agents/L19_From_we_need_an_agent_to_a_clear_job)

</details>

### 3. Minute 10. Does this need an agent at all?

<details>
<summary>A short answer</summary>

Mostly no. "Monday's 85 dollars were booked twice" has known steps: a workflow. "Some shop took my money twice, weeks ago" needs looking, asking back and looking again: a small agent in the middle, with a step limit, and fixed code around it.

To read more: [Lesson 1: What is an AI agent?](../../Module_1_Foundations/L01_What_is_an_AI_agent), [Lesson 24: Practice 2: an agent for a hospital](../../Module_3_Designing_agents/L24_Practice_2_an_agent_for_a_hospital)

</details>

### 4. Same day, same shop: 85 dollars and 85 dollars. Booked twice?

<details>
<summary>A short answer</summary>

Perhaps. Or bought twice: two tickets for two friends are two real payments. So the same amount is not enough. The bank's own people write the rule. For example, all of this must be true:

- One receipt number was booked twice
- Nothing has been paid back yet
- There is no dispute at the card company

Not clear? A clerk looks. The model must not decide it: it sees two equal lines and a letter.

To read more: [Lesson 16: The model proposes, the harness decides](../../Module_2_One_reliable_agent/L16_The_model_proposes_the_harness_decides), [Lesson 27: How to never pay twice](../../Module_4_Tools_and_connections/L27_How_to_never_pay_twice)

</details>

### 5. Next week, the same customer writes again: "I was charged twice." Does he get 85 dollars more?

<details>
<summary>A short answer</summary>

No. The key of a payback is made from the shop and the receipt number, not from the message or the day. The rule finds that it was paid back already. For one double booking, the money comes back at most once.

To read more: [Lesson 27: How to never pay twice](../../Module_4_Tools_and_connections/L27_How_to_never_pay_twice)

</details>

### 6. One customer, one day, five requests of 90 dollars each. And now?

The agent may pay back up to 100 dollars alone.

<details>
<summary>A short answer</summary>

A limit for each payment would let all five pass. Count per customer over a fixed time. The first passes; with the second it would be 180 dollars, so a clerk gets it, and sees all five together. A limit for all customers per day too.

To read more: [Lesson 27: How to never pay twice](../../Module_4_Tools_and_connections/L27_How_to_never_pay_twice)

</details>

### 7. All five arrive in the same second. Each one looks: nothing paid yet.

This follows question 6: five requests of 90 dollars, and a limit of 100 dollars for each customer.

<details>
<summary>A short answer</summary>

Looking first and writing later is not enough. In the refund book, both must be one single step: write 90 dollars only if the sum stays within the limit. Then the second request hears no.

</details>

### 8. The bank's old core system doesn't answer. Was the money sent?

<details>
<summary>A short answer</summary>

Unknown. Not "failed":

- The key was saved before the first try
- Look first. Nothing there? Same key, not a new one
- Still silent: a clerk, and an honest sentence
- In the evening: compare both books

Ask early if this old system knows such keys. If not, your code does not repeat the payment by itself.

To read more: [Lesson 27: How to never pay twice](../../Module_4_Tools_and_connections/L27_How_to_never_pay_twice)

</details>

### 9. At midnight, the refund rule changed. Which rule counts for this case?

A customer wrote ten minutes before midnight. The agent decides ten minutes after midnight.

<details>
<summary>A short answer</summary>

That is not the agent's choice, and not yours:

- The bank fixes it: for example, the day of the claim
- Each rule carries: valid from, valid until
- Code picks the version, and writes it down
- Test: one claim before midnight, one after

To read more: [Lesson 33: Finding the right page](../../Module_5_Knowledge/L33_Finding_the_right_page), [Lesson 36: The answer is wrong](../../Module_5_Knowledge/L36_The_answer_is_wrong)

</details>

### 10. Prove that it treats all groups of customers the same.

<details>
<summary>A short answer</summary>

I can't prove it. I can test it:

- Pairs: change only the language, name or age
- Same facts, so the same decision
- Real cases: refused, waiting, sent to a clerk, by group
- Old cases can be unfair, too: people decided them

And if your rule never sees a name? The model still reads the letter. If it understands one language worse, the claim may never reach the rule.

To read more: [Lesson 59: What can ten numbers say?](../../Module_8_Prove_it_run_it/L59_What_can_ten_numbers_say)

</details>

### 11. 200 old cases, 0 wrong payments. So it makes no wrong payments?

Your bank agent made no wrong payment in a test with 200 old cases.

<details>
<summary>A short answer</summary>

No. An agent that is wrong in 3 of 200 cases on average would still show zero in about 1 test of 20. So keep the limit small. Then run today's cases in the shadow beside a clerk, and look closely where they disagree.

To read more: [Lesson 65: A calm release](../../Module_8_Prove_it_run_it/L65_A_calm_release)

</details>

### 12. The auditor asks: why was this customer refused?

<details>
<summary>A short answer</summary>

Open the record your code wrote then: who acted and which version, for whom, what was asked and when, the evidence (two payments with two different receipt numbers), the rule version valid at that time, and the decision, with a way to a clerk.

To read more: [Lesson 55: Who answers when an agent is wrong?](../../Module_7_Trust/L55_Who_answers_when_an_agent_is_wrong)

</details>

### 13. Hospital, minute 0. Which question comes first now?

The task for questions 13 to 22: design an agent that books, moves and cancels appointments in a hospital, by message and by telephone.

<details>
<summary>A short answer</summary>

Ask the dangerous one first:

- What happens when somebody has an emergency?
- Who is the patient: the caller, or somebody else?
- What counts as medical advice?
- Which calendar decides, and what may we read?

To read more: [Lesson 24: Practice 2: an agent for a hospital](../../Module_3_Designing_agents/L24_Practice_2_an_agent_for_a_hospital)

</details>

### 14. Minute 10. What do you draw first?

<details>
<summary>A short answer</summary>

Not the agent: the bell, which is the alarm that calls a person. A fixed rule in code reads each message, and words such as chest pain bring a person at once. Only then a router, a small agent for booking, the calendar and the front desk. In a bank you draw the normal case first; here the exception.

</details>

### 15. Why may the model not decide whether it's serious?

"Serious" means: is this message an emergency?

<details>
<summary>A short answer</summary>

It may ring the bell too, but it may never say "this isn't serious":

- It can be wrong, and sound sure
- "How ill is she?" is a doctor's question
- On the high-risk list of the EU AI Act: sorting emergency patients, and classifying emergency calls. So the hospital asks a lawyer before you build

</details>

### 16. The telephone: a chain of three stations, or one speech model?

<details>
<summary>A short answer</summary>

For version one, the chain: there is text in the middle, so the bell can read it and code can check an answer before it is spoken. The price is waiting and a lost tone of voice. Measure on real calls.

To read more: [Lesson 30: Agents that see, click and speak](../../Module_4_Tools_and_connections/L30_Agents_that_see_click_and_speak)

</details>

### 17. "Mr. Rao. I'm his daughter, trust me!" May she move it?

Maria calls. She wants to move an appointment for her father, Mr. Rao.

<details>
<summary>A short answer</summary>

Not yet. The voice is no proof:

- First: who is calling? A login, or a code
- Then: may she act for him? The hospital's own list
- Not on the list: the front desk
- Until then, don't even say that he has an appointment

To read more: [Lesson 24: Practice 2: an agent for a hospital](../../Module_3_Designing_agents/L24_Practice_2_an_agent_for_a_hospital), [Lesson 52: Who are you?](../../Module_7_Trust/L52_Who_are_you), [Lesson 53: What may you do?](../../Module_7_Trust/L53_What_may_you_do)

</details>

### 18. "Oh, that was last year!" Was the bell a mistake?

In the middle of a booking, the caller said: "He has chest pain, by the way." The bell rang, and a person took the call.

<details>
<summary>A short answer</summary>

No. A false alarm costs a few minutes. A miss can cost a life. So the net is wide on purpose. Still count the false alarms, because if the bell rings all day, people stop running.

</details>

### 19. Two callers want the last slot at ten. Where did you solve this?

<details>
<summary>A short answer</summary>

At the bank: five requests in one second. It is the same problem. "Hold ten o'clock for me, if it is open" is one single step in the calendar, so only one can win. A hold ends by itself after a few minutes. A line in the prompt can't do that.

To read more: [Lesson 24: Practice 2: an agent for a hospital](../../Module_3_Designing_agents/L24_Practice_2_an_agent_for_a_hospital)

</details>

### 20. "Thursday at nine, right?" "Yes." And the call drops. Booked?

<details>
<summary>A short answer</summary>

Unknown. When the caller rings again, check who is calling, then look in the calendar before booking. If it is booked, say so. If not, book with the same key. Moving has two steps: first take the new slot, then give back the old one.

</details>

### 21. The calendar system is down. What does the agent do now?

<details>
<summary>A short answer</summary>

Less, and honestly:

- It promises nothing: no slot from its memory
- It writes down a wish: name, number, good days. And it says: this is not an appointment yet
- After a few failures it stops knocking
- Later: look first, then book, then tell her
- The bell still rings

To read more: [Lesson 46: MCP goes down, A2A goes across](../../Module_6_Teams/L46_MCP_goes_down_A2A_goes_across)

</details>

### 22. And if the speech to text is down? Can your bell still hear?

<details>
<summary>A short answer</summary>

No. The bell reads text, so without text it is deaf. Then no agent answers: the call goes straight to a person, or to a fixed message if all lines are busy.

</details>

### 23. A third house: a school. What do you ask in minute 0?

The agent of a school answers parents and takes reports of sick children.

<details>
<summary>A short answer</summary>

Mine, for the school:

- Worst: a child is missing, and all think she's ill
- Ask: who may report a child as ill?
- Not sure: a person calls the parents, at once
- Draw first: the way of the missing child

</details>

## What this shows, and what it doesn't

These are practice questions that we wrote, not a list from any company. Each interview is different, and a good answer also uses what you have really built.

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../README.md)</sub>
