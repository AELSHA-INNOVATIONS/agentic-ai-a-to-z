# The words of the course

312 words that you will meet at work, in interviews and in documentation. For each one: what it means in plain words, our picture from the kitchen, and the lesson that explains it properly.

In our kitchen, the **cook** is the model and the **kitchen** around him is the harness. Cook and kitchen together are the agent.

## 1. Foundations

| Word | What it means | In our kitchen | Lesson |
|---|---|---|---|
| **Language model** | A program that writes text piece by piece from the text it is given. It is stateless: it keeps nothing between two calls. | The cook alone in an empty room | 1 |
| **Hallucination** | An answer that sounds sure but is not supported by facts. | A dish he invents and calls a classic | 1 |
| **Agent** | A system in which a model chooses next steps itself, acts through tools, and repeats until the goal or a stop rule ends it. | A cook who decides while cooking | 1 |
| **Workflow** | Model calls and tools on a path that your code has fixed in advance. | A belt with fixed stations | 1 |
| **Token** | A small piece of text: a word, a part of a word or a sign. Models read and write tokens, and most are paid by token. | One paper snippet of the order | 2 |
| **Message role** | A label on each message, for example system, user, assistant or tool. It says who is speaking. | Whose handwriting is on the paper | 2 |
| **System prompt** | Standing instructions from the builder, sent with each call to the model. | The house rules, laid on the counter in each call | 2 |
| **Temperature** | A setting for how much chance is allowed when the next token is picked. Some new models no longer accept it. | How much he improvises | 2 |
| **Structured output** | The model answers in a fixed form, for example JSON that fits a schema. The form can be checked. The truth is another question. | A printed form instead of a letter | 2 |
| **Parameters** | The learned numbers inside a model, also called weights. Training sets them, a chat does not change them. | The many small dials in the cook's head | 3 |
| **Training** | Guess the next token, measure the error, change the numbers a little, repeat a huge number of times. Later steps teach good answers. | Reading cookbooks with one word covered | 3 |
| **Knowledge cutoff** | Roughly the last date of the texts a model was trained on. Newer facts must come from outside. | The day he closed his last cookbook | 3 |
| **Token embedding** | The learned row of numbers a model starts with for a token. Tokens used in similar ways usually lie close together. | The place of a word on his map | 4 |
| **Attention** | Self-attention: each token takes from itself and the others, more from what fits its question. | Looking around the table and listening | 5 |
| **Attention head** | One of several looks side by side in a layer: multi-head attention. Each has its own numbers. | One of several spotlights on the same row of words | 6 |
| **Feed-forward** | The second step in a layer: a calculation with learned numbers, for each token alone. | After the table, each one works by himself | 6 |
| **Transformer** | A model of many layers built alike. In each one, tokens look at each other, then each is worked on alone. | A house with many kitchen floors | 6 |
| **Time to first token** | The first part of the latency: how long the user waits until the first piece arrives. | The time until the first plate | 7 |
| **Key-value cache** | Saved results for earlier tokens, so that they need not be calculated again for each new token. | Notes on the side of the counter | 7 |
| **Open weights** | The learned numbers may be downloaded and run on your own computers, under a license. | You hire the cook into your own house | 8 |
| **Quantization** | Storing a model's numbers with less precision, so that it needs less memory. A little quality can be lost. | Writing the recipe with rounded grams | 8 |
| **Fine-tuning** | Training a finished model a little further on own examples. Good for behavior and form, weak for changing facts. | A short course in your house style | 8 |
| **Tool** | A function that the model may ask for by name. A program runs it, not the model. | A kitchen tool on the wall | 9 |
| **Tool call** | A written request from the model: tool name and arguments. Your code decides and runs it. Also: function calling. | A slip through the hatch | 9 |
| **Tool schema** | Name, description and fields of a tool. It is what the model sees of the tool before a call. | The label on the tool | 9 |
| **Tool result** | What your code sends back after a tool call, with the ID of that call. | The plate that comes back, with the slip number | 9 |
| **Parallel tool calls** | Several tool calls in one model answer. Whether they really run at the same time is decided by your program. | Three slips at once | 9 |
| **Framework** | Code that others have already written, for the parts that most agents need. | A kitchen kit, so you don't bend each pipe yourself | 10 |
| **Step** | One round of the loop: one model call, and the tools it asks for. In a workflow: one station. | One move at the counter | 10 |
| **Run** | One piece of work, from a new input until the agent stops or pauses. ADK says invocation. | One order | 10 |
| **Session** | One conversation, saved under one ID, with all its runs. LangGraph says thread. | One guest's evening | 10 |
| **State** | The data of the work that your program keeps between steps: messages and other fields. | The order board beside the counter | 10 |
| **Node and edge** | LangGraph: a node is a function that does work, an edge says what runs next. Together they make a graph. | A station, and the way to the next one | 10 |
| **Runner** | ADK: the part that runs an agent in a session and saves what happens. | The shift leader who keeps things moving | 10 |
| **Top-p** | A second setting beside temperature: the model may pick only among the likeliest tokens, for example those that together reach ninety percent. |  | 2 |
| **Schema** | A plan that says which fields a form has, and what each one may hold. | A printed form with its boxes | 2 |
| **Greedy decoding** | Always taking the likeliest next token. |  | 2 |
| **Constrained decoding** | Covering up every token that would break a fixed form, so that the form is always right. |  | 2 |
| **Loss** | One number that says how wrong a guess was. | How far the dish is from the card | 3 |
| **Backpropagation** | Calculating, for each learned number, which way makes the loss smaller. |  | 3 |
| **Gradient descent** | Changing the numbers in small steps in the direction that makes the loss smaller. | Turning each dial a tiny bit | 3 |
| **Post-training** | Training after the first long reading, with examples of good answers and with human judgments. | A school of manners | 3 |
| **Sycophancy** | A learned habit of agreeing with the user, even when he is wrong. |  | 3 |
| **Inference** | Using a trained model, without changing its numbers. |  | 3 |
| **Cosine similarity** | A number for how alike two rows of numbers are; 1 means the same direction. |  | 4 |
| **Positional encoding** | Telling the model at which place each token stands. |  | 4 |
| **Causal mask** | The cover that stops a writing model from looking at later tokens. |  | 5 |
| **Dot product** | Multiply two rows of numbers place by place, then add up. |  | 5 |
| **Residual connection** | The result of a step is added to its input, it does not replace it. |  | 6 |
| **Layer normalization** | Keeping the numbers inside a layer at a normal size. |  | 6 |
| **Latency** | How long somebody waits, for the first piece or for the whole answer. | The time until the plate comes | 7 |
| **Prefill and decode** | First the model reads the whole input, then it writes token by token. |  | 7 |
| **Streaming** | Showing each piece of the answer as soon as it is written. | Plates as they are ready | 7, 63 |
| **Reasoning model** | A model that first writes for itself before it answers. | He thinks before he cuts | 8 |
| **Chain of thought** | The steps that a model writes on the way to its answer. |  | 8 |
| **Mixture of experts** | A big model that wakes only a part of its numbers for each token. |  | 8 |

## 2. One reliable agent

| Word | What it means | In our kitchen | Lesson |
|---|---|---|---|
| **Agent loop** | Gather, decide, act, observe, check, and again. Its best-known early form is ReAct: reason, act, observe. | Stir, taste, think, stir again | 11 |
| **Error compounding** | The chance of a fully right result falls with each step, because one wrong step can spoil the rest. | One wrong spice in the first pot | 11 |
| **No-progress check** | Code that notices when the same call brings the same result again. | Somebody sees that he salts the same soup twice | 11 |
| **Trace** | The record of one whole run, step by step. A key part of observability. | The printed receipt | 12 |
| **Event** | One recorded thing in a run: a message, a tool call, a result. ADK keeps a session as events and state. | One line from the printer | 12 |
| **First wrong step** | The earliest step in a trace that went wrong. What follows is usually its consequence. Start the root cause search here. | The first red line on the receipt | 12 |
| **Context window** | The most text a model can handle in one call, input and answer together, measured in tokens. | The counter and its size | 13 |
| **Context rot** | An effect seen in tests: the more text in the window, the less reliably a model finds and uses the right detail. | The order lost on a full counter | 13 |
| **Context engineering** | Deciding what the model sees at each step, and what it does not see. | Setting the counter for the next move | 13 |
| **Few-shot examples** | A few sample inputs with good answers inside the prompt. | Two finished sample plates | 13 |
| **Compaction** | Replacing older messages by a shorter summary in what the model sees, so that work can go on. | Clearing the counter, keeping one card | 14 |
| **Notes** | Facts and plans the agent writes outside the context window and reads again when needed. | A note pinned beside the counter | 14 |
| **Context isolation** | A side job gets its own context window. Its result comes back, its mess does not. | A subagent, a helper with his own counter | 14 |
| **Skill** | A folder with instructions for one kind of work. The agent sees its name and description, and opens the rest when needed. | A closed recipe book with a title | 14 |
| **Harness** | Everything around the model that runs, feeds, limits, checks and records it. | The whole kitchen around the cook | 15 |
| **Guide** | Help that works before the agent acts: rules, examples, clear descriptions. | The recipe | 15 |
| **Sensor** | A check that works after the agent acts: a test, a format check, a review. | The tasting spoon | 15 |
| **Hook** | A function of yours that the framework calls at a fixed point, for example before each tool call. | The window where slips are read | 15 |
| **Permission** | A rule in code that says which action is allowed, for whom, and up to which limit. | The lock on a drawer | 16 |
| **Least privilege** | Give each agent only the rights that its job needs. | One small key, not the big one | 16 |
| **Budget** | A hard limit for the steps, time or money of a run. | The clock and the wallet on the wall | 16 |
| **Ablation** | Taking one part away and testing again, to see whether it helps. | Cooking once without the extra spice | 16 |
| **Outer loop** | A program that starts agent runs by time or event, checks each result, and stops by rule. | The night clock that wakes the kitchen | 17 |
| **Trigger** | The time or event that starts a run without a person typing. | The alarm clock, the door bell | 17 |
| **Loop engineering** | Designing automation that starts agent runs again and again, by time or event, each with a stop condition a machine can check. | Planning the night clock: when it rings, who checks, when it ends | 17 |
| **Independent checker** | A check that runs outside the working agent and that this agent cannot change. | Somebody else tastes | 17 |
| **Branch and pull request** | A branch keeps changes apart. A pull request asks for a review before they join the main code. | A copy of the recipe book, shown before use | 17 |
| **Zero-shot** | A prompt that gives no example of a good answer. |  | 13 |
| **Deterministic** | The same input always gives the same result. |  | 11 |
| **Observability** | Seeing from outside what a system did and why, from the records that it writes. | The wall of dials and the receipts | 12, 60 |
| **Lost in the middle** | A finding that some models overlook what stands in the middle of a long input. |  | 13 |
| **Prompt caching** | Reusing the work for an unchanged beginning of the input. | The part of the counter that stays set | 13, 61 |
| **Subagent** | A helper agent with its own context, called for a side job. | A helper with his own counter | 14, 43 |
| **Progressive disclosure** | Showing only names and short descriptions first, and the rest when it is needed. |  | 14 |
| **Middleware** | LangChain's name for functions that run around model and tool calls. | The window where slips are read | 15 |
| **Reward hacking** | Reaching the measured goal with a trick, not by doing the job. |  | 17 |
| **Flaky test** | A test that sometimes passes and sometimes fails, although nothing has changed. |  | 17 |
| **Receipt** | In our tasks: the notes about one run: what the model read, what it did, and what it cost. | The printed receipt | 12 |

## 3. Designing agents

| Word | What it means | In our kitchen | Lesson |
|---|---|---|---|
| **Agent brief** | A short page: job, success, damage, reach, limits, person. | The plan before the stove | 19 |
| **Success measure** | A number that says whether the job is done well, fixed before building. | Plates counted at the end: right, and wrong | 19 |
| **Level of autonomy (freedom)** | How much an agent may do alone for one action: suggest, prepare, act with undo, act alone. | The dial on the wall | 20 |
| **Reasoning effort** | On models that can think first: how much they may think. More can help with hard steps, and costs time and money. | How long he thinks before he cuts | 20 |
| **Agent specification** | One page with goal, tools, level of autonomy for each action, limits, checks and test cases. | The signed kitchen plan | 20 |
| **Design pattern** | A known, reusable way to arrange model calls, tools and checks for one type of problem. | A basic cooking technique | 21 |
| **Prompt chaining** | Fixed steps in a row. Each model call works on the result of the one before. | Stations on a belt | 21 |
| **Gate** | A check between two steps that lets only good results pass. | The taster between two stations | 21 |
| **Routing** | Deciding which kind of case this is, and sending it to the matching path. | Sorting letters into trays | 21 |
| **Parallelization** | Fixed parts that do not need each other run at the same time, then the results are joined. | Three stoves at once | 21 |
| **Reducer** | LangGraph: the rule for how an update is combined with the old value of a state field. | Add to the list, do not wipe the board | 21 |
| **Orchestrator and workers** | A model splits the job while working, gives parts to workers, and joins the results. | The head cook splits a big order | 22 |
| **Evaluator and optimizer** | One call writes, another judges (LLM as a judge) against clear criteria. Repeat until it passes or a limit ends it. | A cook and a taster | 22 |
| **Best so far** | The best result up to now. It is kept and returned when the limit is reached. | The best plate stays on the table | 22 |
| **Plan and execute** | First the model writes a plan, then the steps are carried out. The plan may be rewritten on the way. | The menu plan on the board | 22 |
| **Human in the loop** | The agent stops at a fixed point until a person approves, changes or refuses. | The plate waits under a cover | 23 |
| **Checkpoint** | A saved copy of the state after a step, so that the run can go on from there later. | The bookmark | 23 |
| **Interrupt** | LangGraph: a call that pauses the run and asks for input. On resume its node starts again from the first line. | Close the book at the bookmark | 23 |
| **Approval fatigue** | People who must approve too much click yes without reading. | The hundredth plate gets no look | 23 |
| **Blast radius** | How much damage one mistake can do. |  | 19 |
| **Benchmark** | A public test for many models. It does not replace your own cases. |  | 20 |
| **Atomic** | Several actions that happen as one single step, so that nobody can slip in between. |  | 24 |
| **Race condition** | Two runs use the same thing at the same time, and the result depends on who is faster. |  | 24 |

## 4. Tools and connections

| Word | What it means | In our kitchen | Lesson |
|---|---|---|---|
| **Tool overload** | So many or so similar tools that the model often picks the wrong one. | Forty-five spoons on one hook | 25 |
| **API** | The agreed way in which one program asks another program for something. | The order window of another house | 26 |
| **Rate limit** | The most calls a service accepts from you in a certain time. | The supplier serves ten people a minute | 26 |
| **Exponential backoff with jitter** | After a failure wait before the next try, longer each time, with a small random delay, and stop after a few tries. | Knock, wait, knock later | 26 |
| **Webhook** | An address of yours that another system calls when something has happened. | "ring us when the parcel is there" | 26 |
| **Contract test** | A small test that a tool still takes and returns exactly what was agreed. | Does the plug still fit? | 26 |
| **Unknown outcome** | A call got no answer, so you do not know whether the action happened. | The waiter left and did not come back | 27 |
| **Idempotency key** | A fixed ID for one intended action, made by code. A service that supports it recognizes a repeat and does not act twice. | The stamp on the order slip | 27 |
| **Idempotent** | Doing it twice has the same intended effect as doing it once. | The same slip number is served once | 27 |
| **Compensation** | A new action that makes up for an earlier one that cannot be undone. In a chain: a saga. | A new dish and a sorry, not a time machine | 27 |
| **Reconciliation** | Comparing your records with the bank's or partner's records, to find differences. | Counting the cash in the evening | 27 |
| **MCP** | Model Context Protocol: an open standard for how AI applications use tools and data that other programs offer. | The standard socket in the wall | 28 |
| **Host, client, server** | Host: the AI application. Client: its connection to one server. Server: the program that offers tools or data. | Kitchen, plug, machine behind the wall | 28 |
| **Resources and prompts** | Resources are data that the application picks. Prompts are ready-made requests that the user picks. | Things to read, and menu cards | 28 |
| **Stateless** | Each request brings all it needs. The protocol keeps no session between two requests. | Each slip is complete by itself | 28 |
| **Handle** | An ID the server returns for something it stores. You send it with later requests. It does not prove who you are. | The number for your coat | 28 |
| **stdio** | The MCP way to talk to a server that the client starts as a program on the same computer. | A machine on the same table | 29 |
| **Streamable HTTP** | The MCP way to talk to a server over HTTP, usually across a network. | A machine behind the wall | 29 |
| **Elicitation** | The MCP way for a server to ask the user for missing input before it goes on. | The machine asks: which size? | 29 |
| **Multimodal model** | A model that takes more than text, for example images or sound. | A cook who also sees and hears | 30 |
| **Computer use** | A model looks at screenshots and asks for clicks and keys. Your code carries them out. | He works with somebody else's machine by eye | 30 |
| **Voice agent** | An agent that listens and speaks in real time. | The cook on the telephone | 30 |
| **Barge-in** | The caller speaks while the agent is speaking, and the agent stops and listens. | The guest interrupts the cook | 30 |
| **Deduplication** | Recognizing the same message when it comes twice, and working on it only once. |  | 26 |
| **Enum** | A field that allows only fixed values. | Boxes to tick | 25 |
| **Polling** | Asking again and again whether something has happened. |  | 26 |
| **Jitter** | A small random extra in each waiting time, so that not everybody comes back at once. |  | 26 |
| **At-least-once delivery** | A message is sent until it is confirmed, so it can come twice. |  | 26, 64 |
| **Saga** | A chain of steps in which each step has a way back. |  | 27 |
| **JSON-RPC** | The message form that MCP uses. |  | 28 |
| **Speech-to-speech model** | One model that hears and speaks, without text in between. |  | 30 |
| **Turn detection** | Deciding when the caller has finished speaking. |  | 30 |

## 5. Knowledge

| Word | What it means | In our kitchen | Lesson |
|---|---|---|---|
| **RAG** | Retrieval-augmented generation: first find fitting text, then let the model answer with it. | First the pantry, then the stove | 32 |
| **Chunk** | A piece of a document that is stored and found as one unit. | One jar | 32 |
| **Embedding** | A list of numbers for a text. Texts with similar meaning usually get lists that lie close together. | The place of a jar on the shelf | 32 |
| **Vector index** | Quickly finds embeddings close to a given one. Fast ones can miss some. Part of a vector database. | The shelf, sorted by what is inside | 32 |
| **Hybrid search** | Semantic search and keyword search, then join both lists. | By what is inside, and by the label | 33 |
| **Reranking** | A second, slower model puts the first search results in a better order. | Tasting the shortlist | 33 |
| **Metadata** | Labels on a chunk: date, product, country, version, who may see it. | The label on the jar | 33 |
| **Recall at k** | The share of all fitting pages that are among the first k results. | Are all the jars we need on the tray? | 34 |
| **Precision at k** | The share of the first k results that really fit. | How many jars on the tray are useful? | 34 |
| **MRR** | Mean reciprocal rank: how early the first good result comes, as an average over all questions. | Is a good jar in front? | 34 |
| **Query rewriting** | Turning a question into better search words, or into several smaller questions. | Asking with the words on the label | 35 |
| **Agentic RAG** | The model decides whether, where and how to search, judges the results, and may search again. | A cook who searches like a detective | 35 |
| **Retrieval grading** | Judging whether the found text can answer the question. | Smell the jar before you use it | 35 |
| **SQL** | A language for asking a database exact questions. It can also change data. | Asking the card cabinet, not the jars | 35 |
| **Faithfulness (groundedness)** | The share of the statements in an answer that the found text supports. | Is each spice really in the jar? | 36 |
| **Access control filter** | Leaving out, before the model reads, what this user may not see. | The locked shelf stays out of the search | 36 |
| **Knowledge graph** | Things as nodes, and named connections between them as edges. | Jars with labeled threads | 37 |
| **Hop** | One step along one edge of a graph. A question that needs several is multi-hop. | Following one thread | 37 |
| **GraphRAG** | A method from Microsoft Research: a model builds a graph from texts, groups it into communities, and writes a summary for each. | A market map with a note for each district | 37 |
| **Local and global search** | Local starts at one thing and looks around it. Global answers from the summaries of the groups. | One stall, or the whole market | 37 |
| **Entity resolution** | Finding out which names mean the same real thing, and joining them. | Two labels, one jar | 38 |
| **Freshness** | How much time may pass until a change in the source is visible in the answer. | How old may the map be? | 38 |
| **Working memory** | What is in the context window now. | The counter | 39 |
| **Episodic memory** | Stored events: what happened, and when. | The diary | 39 |
| **Semantic memory** | Stored facts. | The card box | 39 |
| **Procedural memory** | Stored know-how: instructions and skills. | The recipe books | 39 |
| **Long-term memory** | What is stored outside the session and can be found again in later sessions. | Diary, cards and books | 39 |
| **Superseding** | A new fact ends an old one. The old one stays only as history, with its dates. | The old card is crossed out | 40 |
| **Namespace** | A separate area of a store, for example one for each customer. | A drawer for each guest | 40 |
| **Memory poisoning** | False or hostile text is stored as a memory and works again in later sessions. | A stranger writes in our diary | 40 |
| **Access control list** | A list that says who may see or use something. For a search, copy it from the system that the page comes from. |  | 33 |
| **Short-term memory** | Another name for working memory: what is in the context window now. | The counter | 39 |
| **Semantic search** | Search by meaning, with embeddings. | By what is inside the jar | 32 |
| **Keyword search** | Search by exact words. | By the label on the jar | 33 |
| **Vector database** | A database built around a vector index. |  | 32 |
| **Overlap** | Neighboring chunks share a few sentences. |  | 32 |
| **Cross-encoder** | A model that reads question and page together to judge how well they fit. |  | 33 |
| **Pre-filtering** | Checking date, rights and other labels during the search, not after it. |  | 33 |
| **Text-to-SQL** | A model writes the database question itself. |  | 35 |
| **Multi-hop question** | A question that needs several facts, one after the other. | Following several threads | 37 |
| **Community** | In GraphRAG: a group of things with many connections between them. | A district on the map | 37 |
| **Temporal knowledge graph** | A graph whose connections carry dates. |  | 38 |
| **TTL** | Time to live: an end date that is set when something is stored. |  | 40 |
| **Groundedness** | Another word for faithfulness: is each statement supported by the text? |  | 36, 58 |

## 6. Teams

| Word | What it means | In our kitchen | Lesson |
|---|---|---|---|
| **Multi-agent system** | Several agents, each with its own instructions and context, work on one job. | A brigade: each station is one agent | 42 |
| **Handoff** | An agent gives the conversation and the control to another agent. | "this guest is yours now" | 43 |
| **Agent as a tool** | One agent asks another a single question and keeps control. | "find this out and tell me" | 43 |
| **Supervisor** | An agent that gives out the work, collects results and decides what comes next. | The chief of the brigade | 43 |
| **Hierarchy** | Supervisors that lead other supervisors. | A chief, station chiefs, helpers | 43 |
| **Ping-pong** | Two agents keep handing the same case back and forth. | The plate goes round and nobody serves it | 43 |
| **Work order** | What a helper gets: goal, limits, form of the answer, known facts. | A good order slip | 44 |
| **Provenance** | Where a piece of information comes from: source, date, and who brought it. | The origin on the label | 44 |
| **Partial failure** | One part fails while the others succeed. The result must say what is missing. | One helper comes back with empty hands | 44 |
| **A2A** | Agent2Agent: an open standard for how agents of different teams or companies give each other tasks. | An order to the house across the street | 45 |
| **Agent card** | A JSON file that says who an agent is, what it can do, where to reach it, and how to log in. | The sign at the door | 45 |
| **Artifact** | A2A: a result that a task produces, for example an offer or a label. | What is in the finished parcel | 45 |
| **Correlation ID** | One case number that travels through all systems and stands in all logs. | The same number on every slip | 46 |
| **Circuit breaker** | After repeated failures the calls stop for a while. Then a test call checks whether the service is back. | Do not knock at a closed door | 46 |
| **AG-UI** | Agent-User Interaction protocol: an open standard for the live stream of events between agent and app screen. | The open window: guests see the kitchen at work | 47 |
| **A2UI** | An open format in which an agent describes a screen. The app draws it with its own approved components. | She orders a form, the house prints it | 47 |
| **UCP** | Universal Commerce Protocol: an open standard for how agents and shops handle buying, from finding to checkout. | The same order form in every shop | 47 |
| **AP2** | Agent Payments Protocol: an open standard for proving that a user allowed an agent to pay. | A signed note: buy this, at most this much | 47 |

## 7. Trust

| Word | What it means | In our kitchen | Lesson |
|---|---|---|---|
| **Prompt injection** | Input that makes a model do what its builder did not want. Direct: from the user. Indirect: hidden in content it reads. | A guest's letter that gives orders | 49 |
| **Jailbreak** | Input that tries to make a model break its own safety rules. Many experts count it as a kind of prompt injection. | A guest talks the cook out of his principles | 49 |
| **Lethal trifecta** | Private data, untrusted text and a way out (data exfiltration), together in one agent. A name by Simon Willison. | Safe, stranger's letter, open door | 49 |
| **Quarantined LLM (dual LLM pattern)** | A model without tools or private data that reads untrusted text and fills only fixed fields. | A clerk in the hall who fills in a form | 49 |
| **Threat model** | A list: what must be protected, from whom, through which way, and what stops it. | Walking round the house like a thief | 49 |
| **Guardrail** | A check around the model that allows, changes or blocks an input, an action or an output. | One door | 50 |
| **Defense in depth** | Several different checks, one behind the other, because each can fail. | Several doors, not one | 50 |
| **False positive, false negative** | For a guard: a good request that is blocked, and a bad one that gets through. | A guest kept out, a thief let in | 50 |
| **Fail closed** | If a check is broken or unsure, the action does not happen. | The door stays shut in a power cut | 50 |
| **Masking** | Replacing personal details by placeholders before text is shown or stored. | Black tape over the address | 50 |
| **Sandbox** | A closed place to run code, with limits for files, network, time and memory. | The glass box | 51 |
| **Container** | A package with a program and all it needs, so that it runs the same way on other machines. | A food truck with its own kitchen | 51 |
| **Vault** | A protected store for keys and passwords. Code fetches them when needed. The model does not see them. | The key safe | 51 |
| **Egress allowlist** | A list of the only addresses a program may send data to. | The few valves that lead out | 51 |
| **Red team** | People or tools that attack your own system on purpose, before others do. | A friend who plays the thief | 51 |
| **Authentication** | Checking who somebody is. If it fails: 401. | The badge | 52 |
| **OAuth** | A standard by which a user lets an application act for him without giving it his password. | The guest signs a pass at reception | 52 |
| **PKCE** | A one-time proof: only the application that started the login can swap the authorization code for a token. | The torn half of a ticket | 52 |
| **Access token** | A ticket, usually short-lived, that lets an application use a service within fixed limits. | A visitor pass | 52 |
| **Authorization** | Checking what this somebody may do. If it fails at the door: 403. | The list at the door | 53 |
| **Scope** | A named permission inside a token, for example orders:read. | What is printed on the pass | 53 |
| **Confused deputy** | A helper with strong rights who is tricked into using them for somebody without those rights. | The doorman who opens the safe on request | 54 |
| **Audience** | The service a token was made for. Other services must refuse it. | The door number on the pass | 54 |
| **Token exchange** | Swapping a token at the authorization server for a new one for the next service. Both names can be in it. | A big pass becomes a small one | 54 |
| **Tool poisoning** | Hidden orders in the description of a tool. | A lie on the label of the tool | 54 |
| **Registry** | Your own list of approved agents, tools and servers, with owner and version. | The book of known partners | 54 |
| **Governance** | Who owns each agent, what it may do, who approved it, how it is checked, and how it is stopped. | The house book | 55 |
| **Risk level** | How much harm an agent can do. It decides how much checking the agent needs. | The color on the badge | 55 |
| **Kill switch** | One tested way to stop an agent at once. | The red switch | 55 |
| **Audit trail** | Protected records that show later who did what, for whom, with which version and evidence. | The bound house book, no page torn out | 55 |
| **Data exfiltration** | Data leaves the house on a way that nobody wanted. |  | 49 |
| **Dual LLM pattern** | One model without tools reads strange text, another one with tools never sees that text. | A clerk in the hall, a cook inside | 49 |
| **Domain fronting** | An allowed name outside, another address inside. |  | 51 |
| **OpenID Connect** | A standard on top of OAuth that tells an application who has logged in. |  | 52 |
| **Authorization code** | A short-lived code that the application swaps for an access token. |  | 52 |
| **Bearer token** | A pass that works for whoever holds it. | Like cash | 52 |
| **BOLA, IDOR** | Broken object level authorization: nobody checks whether this record belongs to this user. |  | 53 |
| **RBAC** | Role-based access control: rights come with a role. |  | 53 |
| **JWT** | A signed token; the lines inside are called claims. |  | 54 |
| **Token passthrough** | Handing a token on to a service it was not made for. MCP forbids it. |  | 54 |
| **Rug pull** | A server changes its tools or labels after you have said yes. |  | 54 |

## 8. Prove it, run it

| Word | What it means | In our kitchen | Lesson |
|---|---|---|---|
| **Eval** | A repeatable test for an AI system: a task, a run, and a rule that says pass or fail. | The inspector's tasting card | 57 |
| **Golden set** | A fixed collection of real cases with the expected result. | The dishes he orders at each visit | 57 |
| **Trajectory** | The way a run took: which steps and tools, in which order. | How it was cooked, not only how it tastes | 57 |
| **Regression** | Something that worked before and is broken after a change. | Yesterday it tasted better | 57 |
| **LLM as a judge** | A model that grades another model's answer against a written rule. | A second taster with a card | 58 |
| **Calibration** | Comparing a judge with human grades before you trust it. | Checking the scales with a known weight | 58 |
| **pass@k and pass^k** | pass@k: at least one of k tries works. pass^k: all k tries work. | One good plate, or every plate good | 59 |
| **Slice** | One group of cases that is looked at separately. | One table instead of the whole room | 59 |
| **Confidence interval (95%)** | A range around the counted share. Calculated this way, it holds the true share about 19 times in 20. | Guessing the pot from a few spoons | 59 |
| **Simulated user** | A model that plays a customer to test an agent over several turns. | A friend who plays a difficult guest | 59 |
| **Span** | One timed part of a trace, with start, end and details. Spans can contain spans. | One line on the receipt | 60 |
| **OpenTelemetry** | An open standard for collecting traces, metrics and logs from programs. | Receipt paper that fits every printer | 60 |
| **Sampling** | Keeping only a part of the traces, for example all failures and a few good runs. | Keep the red receipts, a few of the others | 60 |
| **Counterfactual replay** | Running a step again, several times, with one thing changed, to test whether it was the cause. | Cook it again without the suspect spice | 60 |
| **Cost per solved case** | All costs of all tries, plus people's help, divided by the solved cases. | The price of a happy guest | 61 |
| **Prompt cache** | The provider reuses its work for an identical beginning of the input. Reading it again costs less. | The part of the counter that stays set | 61 |
| **Semantic cache** | A store that gives an old answer when a new question is similar enough. | The soup of another guest | 61 |
| **Batch** | Many requests handed in together for later. Often cheaper, not for waiting customers. | The big pot for tomorrow | 61 |
| **Release gate** | An automatic check. If the tests are not good enough, the new version does not go live. | No tasting card, no menu | 63 |
| **Durable execution** | Finished steps are saved outside the program. After a crash the run goes on from there. A step may run twice. | Another helper opens the book at the bookmark | 64 |
| **Queue and worker** | Waiting jobs stand in a queue. Equal workers take them one by one. | The order rail and the helpers | 64 |
| **Fallback model** | A second model, tested before, that takes over when the first is not available. | The substitute cook who knows our menu | 64 |
| **Agent version** | One number for prompt, tools, model, settings, index and code together. | The edition of the whole menu | 65 |
| **Shadow run** | The new version works on copies of real requests. Its answers are compared, not sent. | The new menu is cooked, but nobody is served | 65 |
| **Canary** | A small share of real customers gets the new version first, for a limited time, and the results are judged. | One table tries the new menu | 65 |
| **Rollback** | Going back to an earlier version. It does not undo what was already done in the world. | The old menu is back, the bill is paid | 65 |
| **Rubric** | A grading card for a judge: one clear question, and what counts as pass or fail. |  | 58 |
| **p95** | Ninety-five of a hundred cases are faster than this time. |  | 60 |
| **Position, verbosity and self-preference bias** | Three habits of model judges: the first place, long answers, their own style. |  | 58 |
| **Non-deterministic** | The same input can give another result next time. |  | 59 |
| **Tail sampling** | Deciding after a run whether to keep its trace. |  | 60 |
| **Endpoint** | One address of an API. |  | 62 |
| **Data residency** | The rule in which country data must stay. |  | 63 |
| **Deprecated** | Still running, but announced to be switched off. |  | 65 |
| **Alias** | A name that points to a version and can be moved to another one. | A finger that points | 66 |

## Specials

| Word | What it means | In our kitchen | Lesson |
|---|---|---|---|
| **Threat modeling** | Drawing a system, asking what can go wrong at each place, and deciding what to do about it. | A floor plan with a question at each door | S03 |
| **Trust boundary** | A line between two parts that you don't trust in the same way. | A door on the floor plan | S03 |
| **SBOM** | Software bill of materials: a list of all parts of a program, with versions. For AI parts: AIBOM or ML-BOM. | The list of ingredients on a jar | S03 |
| **SSRF** | Server-side request forgery: a stranger makes your server open an address that he can't reach himself. | He sends our own helper into the cellar | S03 |
| **Error analysis** | Read real runs, note what went wrong, group the notes, and count the groups. | Look at the plates that come back, before you change the menu | S04 |
| **SLO** | Service level objective: a target for a number that matters to your customers, over a fixed time. | 95 of 100 guests get their plate in time, this month | S05 |
| **FinOps** | People who build and people who pay look at the same numbers, and decide together what is worth its price. | The cook and the owner read the same bill | S06 |
| **Model agnostic** | The agent's code doesn't depend on one model or one provider. The model can be changed from outside. | The lamp takes any bulb that fits | S08 |
| **Component eval** | A test of one part alone, with its own cases, before you test the whole team. | Taste the sauce alone, then the whole dish | S09 |
| **Router and cascade** | A router picks the model before the call. A cascade tries the small one first and hands over when a check fails. | First the trainee, then the chef | S09 |
| **CI/CD** | A pipeline that tests each change, and brings good ones to the customers. |  | S04 |
| **Context propagation** | Passing the trace number along, so that spans of two programs join in one trace. |  | S05 |
| **Burn rate** | How fast the allowed errors of a promise are used up. |  | S05 |
| **Unit economics** | Cost and gain for one unit, for example for one solved case. |  | S06 |
| **Infrastructure as code** | Servers and settings are described in files, and built from them. |  | S07 |
| **Startup, readiness and liveness probe** | Have you started? Can you take work? Are you still alive? |  | S07 |
| **Load shedding** | Saying no early when there is too much work. |  | S07 |
| **Vendor lock-in** | You can't change the provider without changing your program. |  | S08 |
| **Supply chain attack** | The attack comes with a package or part that you trust. |  | S08 |
| **SQL injection** | Text from a user is read as a part of a database command. Send it as a parameter. |  | S01 |
| **Cross-site scripting** | Text from a stranger runs as code on your page. |  | S01 |
| **STRIDE** | A known list of six kinds of threats for threat modeling. |  | S03 |
| **Stand-in** | In this repository: the small script that plays the model in our tasks. | A stand-in cook | S02 |
| **LLM01, ASI01 and so on** | Numbers in two OWASP lists: dangers for programs with a language model, and dangers for agents. Write the year beside them. |  | S01 |
| **Gateway** | One door for all model calls, which knows the keys, the prices and the limits. | The front desk | S08 |

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../README.md)</sub>
