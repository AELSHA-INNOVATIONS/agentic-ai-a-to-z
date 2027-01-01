# Interview room 2: The model itself: LLM and transformer

- **You will practice:** 20 interview questions, each answered aloud before you read ours.
- **Time:** about 30 minutes
- **You need:** nothing to install. Use this page as a test when you have finished the lessons it belongs to.

## How to use this page

Read a question. Say your answer aloud. Only then open the fold and compare. Ours is one good short answer, not the only one.
Stella is the agent of the lamp shop in this course. In a real interview, say "a support agent from a course I did".
Numbers come from the examples of the lessons.

## Questions

### 1. What is an LLM? One sentence and one picture, please.

<details>
<summary>A short answer</summary>

A program that has learned from a huge amount of text what usually comes next, and writes piece by piece. Picture: the text so far goes into the model, the model gives each possible token a chance, one is picked and added, and it starts again. The limit: no box checks what is true.

To read more: [Lesson 3: How did the model learn?](../../Module_1_Foundations/L03_How_did_the_model_learn)

</details>

### 2. How is it trained, from random numbers to a helpful assistant?

<details>
<summary>A short answer</summary>

In two parts. First it reads (pretraining): cover the next token, guess, compare, change the numbers a tiny bit, a huge number of times. Then it goes to school: examples of good answers, people or rules that say which answer is better, and tasks that can be checked.

To read more: [Lesson 3: How did the model learn?](../../Module_1_Foundations/L03_How_did_the_model_learn)

</details>

### 3. Why does it hallucinate? And will more training end that?

<details>
<summary>A short answer</summary>

The model goes on with what fits, so a missing fact can still be filled with a good-sounding sentence. Many tests also reward a lucky guess more than "I don't know". More training can make it rarer. It is not shown that training can end it. So give it the facts, allow "I don't know", and check the answer.

To read more: [Lesson 1: What is an AI agent?](../../Module_1_Foundations/L01_What_is_an_AI_agent), [Lesson 3: How did the model learn?](../../Module_1_Foundations/L03_How_did_the_model_learn)

</details>

### 4. When do you pay for a model that thinks first?

<details>
<summary>A short answer</summary>

When the facts are there and the way to the answer is long. Not for simple sorting, and it can't bring a missing fact. You usually pay for its notes, and the first word comes later. So run the same cases both ways, then decide.

To read more: [Lesson 8: Which kind of model for which job?](../../Module_1_Foundations/L08_Which_kind_of_model_for_which_job)

</details>

### 5. What is a token? And why care, if we go live in Tamil and Arabic?

<details>
<summary>A short answer</summary>

A token is a small piece of text: a word, part of a word, or a sign. You usually pay for tokens, wait for them, and they fill the context window. Other languages can need more tokens for the same sentence. In the lesson's example, "Where is my order?" was 5 tokens in English, and 7 in Tamil and 5 in Arabic with a newer cut (23 and 10 with an older one). So count your own texts.

To read more: [Lesson 2: What can the model really do?](../../Module_1_Foundations/L02_What_can_the_model_really_do)

</details>

### 6. Embedding of a token, embedding of a text: is that the same?

<details>
<summary>A short answer</summary>

No. Both are a row of numbers, like a place on a map, but the jobs differ. A token embedding is one row for one token, looked up in a table, where the model starts. A text embedding is one row for a whole text, made by an embedding model, and we use it to find similar texts.

To read more: [Lesson 4: How does a word become a number?](../../Module_1_Foundations/L04_How_does_a_word_become_a_number), [Lesson 32: Finding by meaning](../../Module_5_Knowledge/L32_Finding_by_meaning)

</details>

### 7. Explain attention. No formula, and the pen stays on the table.

<details>
<summary>A short answer</summary>

Each word takes information from itself and from other words, more from those that fit its question. Picture a long dinner table: each word has a question, wears a label, and brings a gift. In "the lamp does not fit into the box, because it ...", the label of "lamp" can fit the question of "it" best. In a model that writes, a word can look only at itself and at the words before it.

To read more: [Lesson 5: Attention](../../Module_1_Foundations/L05_Attention)

</details>

### 8. Now take the pen. The formula of attention, please. And why the root?

<details>
<summary>A short answer</summary>

Attention(Q, K, V) = softmax(Q times K transposed, divided by the root of d_k) times V. Each question is compared with each label (scores), softmax turns the scores into shares that add up to 1, and the gifts V are added by share. d_k is the size of a key in one head, not the number of tokens. The longer the key, the bigger the scores can get. Without the root, almost everything can go to one word, and learning nearly stops.

To read more: [Lesson 5: Attention](../../Module_1_Foundations/L05_Attention)

</details>

### 9. Why several heads, and not one?

<details>
<summary>A short answer</summary>

One head gives a word one set of shares, but a word has several questions at once. Several heads look side by side, each with its own learned numbers, and their results are joined.

- In the model of 2017: 8 heads with 64 numbers each, together 512, so about the same work as one big head
- Nobody hands out the jobs. They come from training, and many heads have no clear one
- In one translation model, 38 of 48 heads that read the input were taken out, with hardly any loss

To read more: [Lesson 6: The transformer](../../Module_1_Foundations/L06_The_transformer)

</details>

### 10. What is missing in this drawing? And what is it for?

The drawing shows one floor of a transformer: the row of a word, then "Look around", then "Think alone", then the next floor.

<details>
<summary>A short answer</summary>

The two "add" steps (residual connections). What looking around brings is added to the old row, and what thinking brings is added too. The old row is not replaced. This makes very deep models easier to train. Normalization also keeps the numbers in a usable range.

To read more: [Lesson 6: The transformer](../../Module_1_Foundations/L06_The_transformer)

</details>

### 11. BERT, GPT and the original transformer: what is the difference?

<details>
<summary>A short answer</summary>

The question is who may look where. The original (2017) has an encoder that reads and a decoder that writes, and was made to translate. BERT keeps only the encoder, looks both ways, and is good at understanding, such as sorting. GPT keeps only the decoder, looks back, and writes what comes next.

To read more: [Lesson 6: The transformer](../../Module_1_Foundations/L06_The_transformer)

</details>

### 12. How does the model know the order of the words?

<details>
<summary>A short answer</summary>

Usually we tell it, because attention adds up gifts, and a sum doesn't say who sat where. So each token also gets its place. The 2017 model added a pattern of numbers for each place at the start. Llama 3 lets the place turn the question and the label inside attention (RoPE), so the distance between two words counts.

To read more: [Lesson 4: How does a word become a number?](../../Module_1_Foundations/L04_How_does_a_word_become_a_number)

</details>

### 13. Why did transformers replace recurrent networks?

<details>
<summary>A short answer</summary>

Waiting and whispering. A recurrent network goes word after word, and word 100 hears of word 1 only through a long chain. In a transformer, a whole text is worked on side by side in training, and word 100 can look at word 1 directly. But it still writes token by token. And attention itself is older than 2017: it helped a recurrent model to translate in 2014.

To read more: [Lesson 6: The transformer](../../Module_1_Foundations/L06_The_transformer)

</details>

### 14. Eight seconds of nothing, then the text flows. Why? And what is the KV cache?

<details>
<summary>A short answer</summary>

First the model reads the whole context, and that takes time. For each token it keeps a note (key and value) on each floor: the KV cache. When it writes, it works out only the new token and looks back at the notes. In the lesson's tiny model, 200 tokens took 460 ms without the notes and 47 ms with them. The wait can have other causes too: the model thinks first, or the request waits in a queue. So measure the time to the first token, and the tokens per second.

To read more: [Lesson 7: How is an answer born?](../../Module_1_Foundations/L07_How_is_an_answer_born)

</details>

### 15. "The cost of attention grows with the square." What does that mean?

<details>
<summary>A short answer</summary>

Twice the text means about four times the pairs: about half a million pairs for 1,000 tokens and two million for 2,000 (one head, one floor). Real systems calculate the same result faster (FlashAttention) or share keys and values between heads: in both, all pairs stay. Only a window, which looks at near tokens only, really cuts the pairs. And the whole answer is not four times slower: the other work only doubles.

To read more: [Lesson 7: How is an answer born?](../../Module_1_Foundations/L07_How_is_an_answer_born)

</details>

### 16. Mixture of experts: one expert for law, and one for medicine?

<details>
<summary>A short answer</summary>

No, the name is a trap. It is a model with many parts, and only some work on each token. A small router picks, for example, 2 of 8 parts, again on every floor. What each part is good at comes out of training. It saves calculation, not space: all parts must be ready, because the next token may need the others.

</details>

### 17. "Stella must know our prices, and sound like us." Prompt, retrieval or fine-tuning?

<details>
<summary>A short answer</summary>

Ask: is it a fact or a habit? A price is a fact that changes, so a tool reads it, or it stands on a page in the context. Many pages: retrieval. The tone is a habit: a good prompt with a few examples first, then perhaps fine-tuning. LoRA trains a small set of extra numbers and keeps the big model as it is. Don't train prices in: they change, and training on new facts can make a model invent more.

</details>

### 18. And our letters may not leave our house. Which model now?

This follows question 17. The shop owner adds that the customer letters may not leave the company.

<details>
<summary>A short answer</summary>

One with open weights, which you can run on your own computers. Then updates and protection are your job, and you read the license first. Check that it fits: 12 billion numbers need about 27 GB with 16 bits each, or about 7 GB with 4 bits (quantization). Then test it on your own cases.

To read more: [Lesson 8: Which kind of model for which job?](../../Module_1_Foundations/L08_Which_kind_of_model_for_which_job)

</details>

### 19. You see this attention map. What may you conclude?

An attention map from a real model shows a thick, bright line from one word back to the word "lamp".

<details>
<summary>A short answer</summary>

Only where this head looked, for this text. Not why the model gave its answer. In the course's tiny model, one head looked mostly at the right word, and without it far fewer answers were right. One picture alone does not prove that. You have to test it: change one word, or switch the head off, and measure again.

To read more: [Lesson 6: The transformer](../../Module_1_Foundations/L06_The_transformer)

</details>

### 20. "What is a transformer?" "Attention Is All You Need!" "Attention to what?"

Someone says: "Attention is all you need." The reply: "Attention to what?" Answer it in one minute.

<details>
<summary>A short answer</summary>

In a model that writes, each word pays attention:

- To itself, and to the words before it
- More to those whose label fits its question
- Question, label, gift: three rows, made with learned numbers
- But not only that: each word also thinks alone, on each floor

</details>

## What this shows, and what it doesn't

These are practice questions that we wrote, not a list from any company. Each interview is different, and a good answer also uses what you have really built.

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../README.md)</sub>
