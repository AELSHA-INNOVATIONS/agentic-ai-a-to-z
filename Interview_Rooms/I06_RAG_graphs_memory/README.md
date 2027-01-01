# Interview room 6: RAG, graphs, memory

- **You will practice:** 20 interview questions, each answered aloud before you read ours.
- **Time:** about 30 minutes
- **You need:** nothing to install. Use this page as a test when you have finished the lessons it belongs to.

## How to use this page

Read a question. Say your answer aloud. Only then open the fold and compare. Ours is one good short answer, not the only one.
Stella is the agent of the lamp shop in this course. In a real interview, say "a support agent from a course I did".
Numbers come from the examples of the lessons.

## Questions

### 1. What is RAG, and what makes it agentic?

<details>
<summary>A short answer</summary>

First find, then write:

- Find fitting text, then let the model answer with it
- Nobody changes the model. It reads, and names the page
- Agentic: the model decides whether, where and how to search
- It judges what came back, and may search again

The price: more model calls. If one search is usually enough, stay with it.

To read more: [Lesson 32: Finding by meaning](../../Module_5_Knowledge/L32_Finding_by_meaning), [Lesson 35: Search like a detective](../../Module_5_Knowledge/L35_Search_like_a_detective)

</details>

### 2. RAG, fine-tuning or long context? Which one for which wish?

Three wishes from an office: "What does our leave policy say today?", "Write letters in the tone of our team", and "Answer questions about this one thin handbook".

<details>
<summary>A short answer</summary>

Is a fact or a habit missing? Today's leave policy changes: RAG, and show the page. Letters in our tone are a habit: examples first, then perhaps fine-tuning. One thin handbook: put all of it into the input. Don't train the documents in: a page can be left out for one reader, but what is trained in is there for everybody.

To read more: [Lesson 32: Finding by meaning](../../Module_5_Knowledge/L32_Finding_by_meaning)

</details>

### 3. How do you cut your documents, and how do you find the right piece?

<details>
<summary>A short answer</summary>

Start with the documents, not with settings. Cut at the headings and keep a rule with its exception. Give each piece its heading and labels (valid from, who may see it). Search by meaning and by exact words, with filters, join the lists (RRF), let a reranker read the best 50, and give the model the best 5. Then test on real questions.

To read more: [Lesson 33: Finding the right page](../../Module_5_Knowledge/L33_Finding_the_right_page), [Lesson 34: How good is the search?](../../Module_5_Knowledge/L34_How_good_is_the_search)

</details>

### 4. And with ten million pieces? Is that still fast?

<details>
<summary>A short answer</summary>

An index skips most pieces, so it stays fast, but it can miss a near one (HNSW is a common kind). For some questions, also run the slow exact search and count what the index misses.

To read more: [Lesson 32: Finding by meaning](../../Module_5_Knowledge/L32_Finding_by_meaning)

</details>

### 5. The answer cites a source. So it is grounded?

<details>
<summary>A short answer</summary>

Not yet. A link only shows where to look. Ask three questions: Does the page say this (supported)? Is it the right page for that day (valid)? Does it answer what the customer asked (answered)?

To read more: [Lesson 36: The answer is wrong](../../Module_5_Knowledge/L36_The_answer_is_wrong)

</details>

### 6. "Compare our 2024 and 2025 leave policy, and say who is affected." Design it.

<details>
<summary>A short answer</summary>

One search may bring pages of only one year, and "who is affected" stands on no page. Ask who wants to know and what they may see. Search the 2024 and the 2025 policy separately, check that both were found, compare, then use the staff list for who is affected, and say what is missing.

To read more: [Lesson 35: Search like a detective](../../Module_5_Knowledge/L35_Search_like_a_detective), [Lesson 41: Practice 4: the messy archive](../../Module_5_Knowledge/L41_Practice_4_the_messy_archive)

</details>

### 7. Nobody can find the policy of 2024. What does it write?

The task was to compare the 2024 and 2025 leave policy.

<details>
<summary>A short answer</summary>

"I found only the 2025 policy, so I can't compare them." It does not write "nothing has changed".

</details>

### 8. What is GraphRAG?

<details>
<summary>A short answer</summary>

A method from Microsoft Research: a model builds a graph from texts, groups it, and writes a summary for each group before anybody asks. A local search starts at one thing and looks around. A global search ("what are the big themes?") goes through the group summaries, and that costs. Some people say GraphRAG for any search with a graph, so say which one you mean.

To read more: [Lesson 37: When the answer is between the pages](../../Module_5_Knowledge/L37_When_the_answer_is_between_the_pages)

</details>

### 9. When is a graph worth it, and when is a search enough?

<details>
<summary>A short answer</summary>

When the answer lies between pages, through several connections, such as whether an order is hit by a recall. If it stands on one page, search. If it is a count, ask the database. A graph is not always more accurate, so test it on your own questions.

To read more: [Lesson 37: When the answer is between the pages](../../Module_5_Knowledge/L37_When_the_answer_is_between_the_pages), [Lesson 38: Build a graph and keep it alive](../../Module_5_Knowledge/L38_Build_a_graph_and_keep_it_alive)

</details>

### 10. "Which suppliers are indirectly exposed if this factory closes?" Design it.

<details>
<summary>A short answer</summary>

Store each connection with a fixed company number, a direction (who buys from whom), from when until when, and the page that says so. Start at the closed factory and go back along "buys from", step by step: who buys there is direct, who buys from them is indirect. A contract that ended is off today's list. Then hand over:

- Not a list of names, but a path for each name
- A limit for the number of steps, and a note if the map went on
- From the contracts: is there a second source?
- A person decides who gets the first phone call

To read more: [Lesson 37: When the answer is between the pages](../../Module_5_Knowledge/L37_When_the_answer_is_between_the_pages), [Lesson 38: Build a graph and keep it alive](../../Module_5_Knowledge/L38_Build_a_graph_and_keep_it_alive)

</details>

### 11. The query runs and brings zero rows. So nobody is exposed?

This follows question 10: the query looks in the graph for all companies that depend on the factory.

<details>
<summary>A short answer</summary>

"I found nothing" is not "there is nothing". One company may have two names, the map may be older than the contract, or the way may be longer than the limit. Say that before they ask.

</details>

### 12. The agent writes the query itself, in SQL or Cypher. What are the risks?

<details>
<summary>A short answer</summary>

The query can do all that the account allows. So limit the account: read only, rights set outside the model by the login, limits for time and rows, names checked against your own list (with a wrong name for a connection, the query finds half and shows no error). For questions that come every day, write and test the query yourself, and let the model fill in only the order number. Test with questions where you know the right number, because a wrong query can have perfect grammar.

To read more: [Lesson 35: Search like a detective](../../Module_5_Knowledge/L35_Search_like_a_detective), [Lesson 38: Build a graph and keep it alive](../../Module_5_Knowledge/L38_Build_a_graph_and_keep_it_alive), [Lesson 53: What may you do?](../../Module_7_Trust/L53_What_may_you_do)

</details>

### 13. Your documents change every day. Still GraphRAG?

<details>
<summary>A short answer</summary>

For a part of it, perhaps:

- Ask first: what changes, and how fast must we see it?
- Fresh text goes into the normal search
- Lasting connections go into the graph, with dates
- A page changes: renew its edges, and the notes they touch

To read more: [Lesson 38: Build a graph and keep it alive](../../Module_5_Knowledge/L38_Build_a_graph_and_keep_it_alive)

</details>

### 14. Lumo stops buying from Nord. Do you delete the edge?

A graph of suppliers. Lumo makes lamps, Nord makes batteries, and the edge says "Lumo buys from Nord".

<details>
<summary>A short answer</summary>

No. It gets an end date. Lamps that were built while it was true still need it, for example at the next recall.

</details>

### 15. Which kinds of memory can an agent have? Sort the four notes.

The four notes of an appointment agent: "Can he come at ten?", "Yesterday she canceled", "She books for her father", and "how to move an appointment".

<details>
<summary>A short answer</summary>

Working memory is what is in the context window now: "Can he come at ten?" Episodic is an event, with a day: "Yesterday she canceled." Semantic is a fact: "She books for her father." Procedural is how to do something: "how to move an appointment". The last three are long-term memory. They age differently: that somebody said something on a day stays true, but the fact itself can end.

To read more: [Lesson 39: What is worth remembering?](../../Module_5_Knowledge/L39_What_is_worth_remembering)

</details>

### 16. Vector store, key-value, relational or graph: where does a memory go?

<details>
<summary>A short answer</summary>

Ask what you will ask later. One customer's card: key-value. Questions with conditions: relational tables. "Something similar": vector search. Connections: a graph. Start with one database if it can do several jobs. A fact that must never be missed, such as an allergy, stands on the card and is read each time. A search by meaning can miss it.

To read more: [Lesson 39: What is worth remembering?](../../Module_5_Knowledge/L39_What_is_worth_remembering)

</details>

### 17. Design a memory for an assistant that serves one person for a year.

<details>
<summary>A short answer</summary>

Not "store every message and search": old and new cities would both be found. Write a card with the fact, who said it and the day. A new fact ends the old card, which stays as history. Merge repeated notes, and bring up only what fits the question. Ask before you keep health data. Code opens only this person's memory, and the person can see it and have it deleted.

To read more: [Lesson 39: What is worth remembering?](../../Module_5_Knowledge/L39_What_is_worth_remembering), [Lesson 40: Which memory is true?](../../Module_5_Knowledge/L40_Which_memory_is_true)

</details>

### 18. In the evening we delete his card. In the morning, it's back. Why?

A customer's memory card.

<details>
<summary>A short answer</summary>

- A program that runs at night read the old chats, and wrote the card again
- So delete at the source, too: chats, index, cache, merged notes
- And remember the IDs of those messages, not their text
- Some records must be kept by law. Ask somebody who knows

</details>

### 19. Can somebody attack an agent through its memory?

<details>
<summary>A short answer</summary>

Yes, and the attack outlives the chat: a wish saved on Monday can sound like a shop decision on Tuesday (memory poisoning). Store only planned fields with who said them, no prices, rights or rules, with an end date and a log of each write. Limits stay in code.

To read more: [Lesson 40: Which memory is true?](../../Module_5_Knowledge/L40_Which_memory_is_true)

</details>

### 20. Only the field "city" may be saved. Is that enough?

Your memory accepts one field only: the city.

<details>
<summary>A short answer</summary>

No. A text field takes any text, including an order to the agent. So the city must be on a list of cities, and otherwise a person looks. A memory may tell the agent something. It may never give it an order.

To read more: [Lesson 56: Practice 6: attack Stella, then defend her](../../Module_7_Trust/L56_Practice_6_attack_Stella_then_defend_her)

</details>

## What this shows, and what it doesn't

These are practice questions that we wrote, not a list from any company. Each interview is different, and a good answer also uses what you have really built.

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../README.md)</sub>
