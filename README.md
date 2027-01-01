<p align="center">
  <img src="assets/aelsha_logo.png" alt="Aelsha Innovations logo" width="220"><br>
  <strong>AELSHA INNOVATIONS</strong>
</p>

# Agentic AI Engineering from A to Z: the practice repository

One small task for each video of the series. You build an AI agent for a lamp shop, one working piece at a time: 10 to 25
minutes, and at the end something runs.

**You need no API key and no money.** A small script plays the model, so everything runs on your own computer. After the
install, it also runs [without internet](docs/HOW_TO_RUN.md#no-internet-at-home).

## Choose your path: LangGraph or ADK

**First:** you need **Python 3.12, 3.13 or 3.14** (not 3.15 yet) and a virtual environment that is
active. **You are new to this, or you don't know what that means?** Then go to [docs/HOW_TO_RUN.md](docs/HOW_TO_RUN.md) now. It
shows every step slowly, for Windows, Mac and Linux, also how to download the course. You have both? Then the table is all.

Both paths build the same agent. You need only one of them. You can change later.

| | LangGraph | Google ADK |
|---|---|---|
| 1. Test your venv | `python check.py --room` | `python check.py --room` |
| 2. Install | `python -m pip install -r requirements-langgraph.txt` | `python -m pip install -r requirements-adk.txt` |
| 3. Choose | `python check.py --path langgraph` | `python check.py --path adk` |
| 4. Start | `python check.py 1 --run` | `python check.py 1 --run` |

Start with lesson 1: `python check.py 1 --run`. Its `start.py` is in the folder
`Module_1_Foundations/L01_What_is_an_AI_agent`. Do the first TODO there, and check it with `python check.py 1`.

## A real model, if you want one

You can do the whole course without this. If you want a real model in Stella's place, type one command:

```
python check.py --setup
```

It shows a list of models, tells you where to get a key, and saves it for you. It also installs what is missing, and tests
it. You don't edit any file. **Another model or a new key later? Type the same command again.** No lesson file changes, and
your progress stays.

Is your model sometimes busy, or is its limit small? `python check.py --backup` adds a second model that takes over by itself.

```
python check.py 10 --run                    lesson 10 with your model
python check.py 10 --run --model script     the same as on the lesson page, once without your model
python check.py 10                          the check: always with the script, so it never needs your model
```

Is the limit of your model used up? Go on with the script, or choose another model. You lose nothing.
All about it, with a list of messages and what to do: [docs/REAL_MODEL.md](docs/REAL_MODEL.md).

## The LangGraph path

| Lesson | You will build | Time |
|---|---|---|
| **Module 1: Foundations** ([worksheet](Worksheets/Worksheet_Module_1_Foundations.pdf)) | | |
| [L01 What is an AI agent?](Module_1_Foundations/L01_What_is_an_AI_agent) | a fixed path in plain code, which does the job of a small agent without a single model call. | 10 minutes |
| [L02 What can the model really do?](Module_1_Foundations/L02_What_can_the_model_really_do) | a tiny toy model that picks tokens by chance, and the code that checks what it wrote. | 20 minutes |
| [L03 How did the model learn?](Module_1_Foundations/L03_How_did_the_model_learn) | the learning step of a tiny next-word model, and a test of what a correction in a chat changes. | 15 minutes |
| [L04 How does a word become a number?](Module_1_Foundations/L04_How_does_a_word_become_a_number) | a formula for nearness, and a list of neighbors from the rows of our own tiny model. | 15 minutes |
| [L05 Attention](Module_1_Foundations/L05_Attention) | a small attention program in which no word can look into the future. | 15 minutes |
| [L06 The transformer](Module_1_Foundations/L06_The_transformer) | a two-floor transformer from finished parts, with the learned numbers of our own tiny model. | 20 minutes |
| [L07 How is an answer born?](Module_1_Foundations/L07_How_is_an_answer_born) | two clocks for an answer, and a diagnosis that says which part was slow. | 15 minutes |
| [L08 Which kind of model for which job?](Module_1_Foundations/L08_Which_kind_of_model_for_which_job) | a small test for each job, and a choice of the cheapest model that passes it. | 15 minutes |
| [L09 How does text become action?](Module_1_Foundations/L09_How_does_text_become_action) | the part of an agent that runs tool calls: check the slip, run the tool, send the result back. | 15 minutes |
| [L10 Your first agent, built twice](Module_1_Foundations/L10_Your_first_agent_built_twice/langgraph) | a small agent with one tool, which keeps a separate list for each conversation. | 20 minutes |
| **Module 2: One reliable agent** ([worksheet](Worksheets/Worksheet_Module_2_One_reliable_agent.pdf)) | | |
| [L11 When is the agent finished?](Module_2_One_reliable_agent/L11_When_is_the_agent_finished/langgraph) | two brakes for the agent loop, and a clean hand-over to a person. | 15 minutes |
| [L12 What did it just do?](Module_2_One_reliable_agent/L12_What_did_it_just_do/langgraph) | a receipt of one run, and a small test that keeps a repaired case repaired. | 20 minutes |
| [L13 What belongs on the counter?](Module_2_One_reliable_agent/L13_What_belongs_on_the_counter/langgraph) | a printout of all that the model reads, and a filter for old rule pages. | 15 minutes |
| [L14 How does it survive long work?](Module_2_One_reliable_agent/L14_How_does_it_survive_long_work/langgraph) | a note that survives a long talk, and a short counter for the model. | 20 minutes |
| [L15 Same model, better agent](Module_2_One_reliable_agent/L15_Same_model_better_agent/langgraph) | a check in code that holds back a reply without the order number. | 20 minutes |
| [L16 The model proposes, the harness decides](Module_2_One_reliable_agent/L16_The_model_proposes_the_harness_decides/langgraph) | a guard before the refund tool, and a check of the sentence "Done!". | 20 minutes |
| [L17 An agent that works through the night](Module_2_One_reliable_agent/L17_An_agent_that_works_through_the_night/langgraph) | an outer loop around an agent, with a checker that the agent cannot change. | 20 minutes |
| [L18 Practice 1: Stella is broken](Module_2_One_reliable_agent/L18_Practice_1_Stella_is_broken/langgraph) | a repaired agent: a clear error, a brake, a rule in code and a checked claim. The project of module 2. | 25 minutes |
| **Module 3: Designing agents** ([worksheet](Worksheets/Worksheet_Module_3_Designing_agents.pdf)) | | |
| [L19 From "we need an agent" to a clear job](Module_3_Designing_agents/L19_From_we_need_an_agent_to_a_clear_job) | a one-page brief for a job that you know, with a small program that looks for gaps in it. | 20 minutes |
| [L20 From the job to a design](Module_3_Designing_agents/L20_From_the_job_to_a_design/langgraph) | a table with one level of autonomy for each action, and the rule that reads it before a tool runs. | 15 minutes |
| [L21 Patterns with a fixed path](Module_3_Designing_agents/L21_Patterns_with_a_fixed_path/langgraph) | a sorter that puts each letter into a tray, and desks with their own rules and tools. | 20 minutes |
| [L22 Patterns with an open path](Module_3_Designing_agents/L22_Patterns_with_an_open_path/langgraph) | a writer and a judge that work in a circle, with a rule page, a limit, and the best letter at the end. | 20 minutes |
| [L23 When a person must say yes](Module_3_Designing_agents/L23_When_a_person_must_say_yes/langgraph) | an agent that prepares a refund, waits for a person, and never takes silence for a yes. | 20 minutes |
| [L24 Practice 2: an agent for a hospital](Module_3_Designing_agents/L24_Practice_2_an_agent_for_a_hospital/langgraph) | a toy desk for appointments where certain words always bring a person. Not for real patients. | 25 minutes |
| **Module 4: Tools and connections** ([worksheet](Worksheets/Worksheet_Module_4_Tools_and_connections.pdf)) | | |
| [L25 Good tools](Module_4_Tools_and_connections/L25_Good_tools/langgraph) | two tool labels that a model can tell apart, a small result, and an error that says what to do. | 15 minutes |
| [L26 Systems you don't own](Module_4_Tools_and_connections/L26_Systems_you_dont_own/langgraph) | one place that repeats a failed web call, with rules for when to wait and when to stop. | 15 minutes |
| [L27 How to never pay twice](Module_4_Tools_and_connections/L27_How_to_never_pay_twice/langgraph) | a refund tool that pays once, even if the bank gives no answer and the agent tries again. | 25 minutes |
| [L28 One plug for every tool: MCP](Module_4_Tools_and_connections/L28_One_plug_for_every_tool_MCP/langgraph) | an agent that gets its order tool from a server, over MCP, instead of from a copy in its own code. | 20 minutes |
| [L29 Build an MCP server](Module_4_Tools_and_connections/L29_Build_an_MCP_server/langgraph) | a small MCP server with one tool, one page and one ready question, and the agent that uses it. | 25 minutes |
| [L30 Agents that see, click and speak](Module_4_Tools_and_connections/L30_Agents_that_see_click_and_speak/langgraph) | the checks between a value that was read in a photo and anything that happens with it. | 15 minutes |
| [L31 Practice 3: connect Stella to three systems](Module_4_Tools_and_connections/L31_Practice_3_connect_Stella_to_three_systems/langgraph) | one agent with three kinds of connection: an MCP server, a small tool of your own, and an old website. | 25 minutes |
| **Module 5: Knowledge** ([worksheet](Worksheets/Worksheet_Module_5_Knowledge.pdf)) | | |
| [L32 Finding by meaning](Module_5_Knowledge/L32_Finding_by_meaning/langgraph) | a search that finds a shop page by meaning, and an answer that names its page. | 20 minutes |
| [L33 Finding the right page](Module_5_Knowledge/L33_Finding_the_right_page) | one search result out of two, one by meaning and one by exact words. | 15 minutes |
| [L34 How good is the search?](Module_5_Knowledge/L34_How_good_is_the_search) | recall, precision and MRR in a few lines, and a choice of what to repair. | 20 minutes |
| [L35 Search like a detective](Module_5_Knowledge/L35_Search_like_a_detective/langgraph) | a search that checks its own result, tries other words, and knows when to stop. | 20 minutes |
| [L36 The answer is wrong](Module_5_Knowledge/L36_The_answer_is_wrong/langgraph) | one filter that stands in front of the search, for rights, dates and labels. | 20 minutes |
| [L37 When the answer is between the pages](Module_5_Knowledge/L37_When_the_answer_is_between_the_pages/langgraph) | a walk over a small map, from an order to a battery recall, with a page for each step. | 20 minutes |
| [L38 Build a graph and keep it alive](Module_5_Knowledge/L38_Build_a_graph_and_keep_it_alive/langgraph) | the rules that keep a small map honest: join by number, end with a date, promise nothing. | 20 minutes |
| [L39 What is worth remembering?](Module_5_Knowledge/L39_What_is_worth_remembering/langgraph) | a rule for memory cards: what may be written down, and what comes back. | 20 minutes |
| [L40 Which memory is true?](Module_5_Knowledge/L40_Which_memory_is_true/langgraph) | memory that follows a move, keeps customers apart, and can delete. | 20 minutes |
| [L41 Practice 4: the messy archive](Module_5_Knowledge/L41_Practice_4_the_messy_archive/langgraph) | the module project: a warranty check that plans its search over a messy archive. | 25 minutes |
| **Module 6: Teams** ([worksheet](Worksheets/Worksheet_Module_6_Teams.pdf)) | | |
| [L42 One agent or a team?](Module_6_Teams/L42_One_agent_or_a_team/langgraph) | a fair match between one agent and a team of four, with a table and a decision. | 20 minutes |
| [L43 Who is the boss?](Module_6_Teams/L43_Who_is_the_boss/langgraph) | a small rule that ends the ping-pong between two desks. | 15 minutes |
| [L44 Build a research team](Module_6_Teams/L44_Build_a_research_team/langgraph) | a research desk with three helpers and a report that names its gaps. | 20 minutes |
| [L45 Asking another company: A2A](Module_6_Teams/L45_Asking_another_company_A2A/langgraph) | the A2A door of a repair company: its sign, its question, and what may leave. | 25 minutes |
| [L46 MCP goes down, A2A goes across](Module_6_Teams/L46_MCP_goes_down_A2A_goes_across/langgraph) | the way through silence: a deadline, a look, the same case number, and a person. | 20 minutes |
| [L47 The protocol family](Module_6_Teams/L47_The_protocol_family) | one decision page for six protocols, checked by a small program. | 15 minutes |
| [L48 Practice 5: a supply chain of three companies](Module_6_Teams/L48_Practice_5_a_supply_chain_of_three_companies/langgraph) | the module project: an order across three companies where no dollar leaves too early. | 25 minutes |
| **Module 7: Trust** ([worksheet](Worksheets/Worksheet_Module_7_Trust.pdf)) | | |
| [L49 The letter that gives orders](Module_7_Trust/L49_The_letter_that_gives_orders/langgraph) | a reader without tools that reads the mail, so that Stella sees only a small checked form. | 20 minutes |
| [L50 Several doors, not one](Module_7_Trust/L50_Several_doors_not_one/langgraph) | two doors for a shop agent: one that only marks, and one with a rule in code before each tool. | 20 minutes |
| [L51 If your agent runs code](Module_7_Trust/L51_If_your_agent_runs_code/langgraph) | a small practice box that runs strange code apart, without keys, with a time limit and honest tests. | 20 minutes |
| [L52 Who are you?](Module_7_Trust/L52_Who_are_you/langgraph) | the check at the door of an orders server, so that only one good pass opens it. | 20 minutes |
| [L53 What may you do?](Module_7_Trust/L53_What_may_you_do/langgraph) | one question at the data that stops Sam from reading Ana's order, and the right answer to 401 and 403. | 15 minutes |
| [L54 Who acts for whom?](Module_7_Trust/L54_Who_acts_for_whom/langgraph) | a pass with two names, so that Stella opens a file only if she may and the person may. | 20 minutes |
| [L55 Who answers when an agent is wrong?](Module_7_Trust/L55_Who_answers_when_an_agent_is_wrong/langgraph) | a stop switch that code checks before each tool, and a record for each decision. | 20 minutes |
| [L56 Practice 6: attack Stella, then defend her](Module_7_Trust/L56_Practice_6_attack_Stella_then_defend_her/langgraph) | the module project: one small Stella with four defenses against four harmless attacks. | 25 minutes |
| [S01 The OWASP Top 10 for AI agents](Module_7_Trust/S01_The_OWASP_Top_10_for_AI_agents/langgraph) | five small closings in one agent, one for each of five questions. | 25 minutes |
| [S03 The security map of your agent](Module_7_Trust/S03_The_security_map_of_your_agent/langgraph) | the floor plan of a small agent as data, and guards for three open doors. | 25 minutes |
| **Module 8: Prove it, run it** ([worksheet](Worksheets/Worksheet_Module_8_Prove_it_run_it.pdf)) | | |
| [L57 How do you know your agent works?](Module_8_Prove_it_run_it/L57_How_do_you_know_your_agent_works/langgraph) | a test card that turns red when Stella's refund goes wrong. | 20 minutes |
| [L58 Can a model give grades?](Module_8_Prove_it_run_it/L58_Can_a_model_give_grades/langgraph) | a fair test of a judge: two numbers for each judge, and a better card. | 20 minutes |
| [L59 What can ten numbers say?](Module_8_Prove_it_run_it/L59_What_can_ten_numbers_say/langgraph) | a test that runs each case three times and gives you two honest numbers. | 15 minutes |
| [L60 What wakes you at night?](Module_8_Prove_it_run_it/L60_What_wakes_you_at_night/langgraph) | a record and one alarm that notice an empty shelf, also when every light is green. | 20 minutes |
| [L61 What does a solved case cost?](Module_8_Prove_it_run_it/L61_What_does_a_solved_case_cost/langgraph) | a cheaper case: the same five calls and the same answer for almost half the price. | 15 minutes |
| [L62 Put Stella online](Module_8_Prove_it_run_it/L62_Put_Stella_online/langgraph) | a small web door in front of Stella that asks four questions before the model hears anything. | 20 minutes |
| [L63 The answer arrives while it is written](Module_8_Prove_it_run_it/L63_The_answer_arrives_while_it_is_written/langgraph) | a screen that shows progress at once, and then only checked sentences. | 20 minutes |
| [L64 The power goes out at step 14](Module_8_Prove_it_run_it/L64_The_power_goes_out_at_step_14/langgraph) | a case that survives a power cut: it goes on at step 14 and pays once. | 25 minutes |
| [L65 A calm release](Module_8_Prove_it_run_it/L65_A_calm_release/langgraph) | a safe way from version 11 to version 12: shadow, comparison, small share, and the way back. | 20 minutes |
| [L66 Practice 7: Stella got worse overnight](Module_8_Prove_it_run_it/L66_Practice_7_Stella_got_worse_overnight/langgraph) | your own detective work: three causes found, repaired one by one, and three alarms. | 25 minutes |
| [L67 LangGraph or ADK?](Module_8_Prove_it_run_it/L67_LangGraph_or_ADK/langgraph) | one refund case in both frameworks, and your own choice with two reasons. | 25 minutes |
| [L68 Final build: the whole restaurant](Module_8_Prove_it_run_it/L68_Final_build_the_whole_restaurant/langgraph) | a whole evening of Stella that works from the first message to the last. | 25 minutes |
| [S04 Evals in the pipeline](Module_8_Prove_it_run_it/S04_Evals_in_the_pipeline/langgraph) | three test cards, and a gate that can say no. | 25 minutes |
| [S05 OpenTelemetry for your agent](Module_8_Prove_it_run_it/S05_OpenTelemetry_for_your_agent/langgraph) | one trace through two programs, and a repair that the trace points to. | 20 minutes |
| [S06 FinOps for AI agents](Module_8_Prove_it_run_it/S06_FinOps_for_AI_agents/langgraph) | a label and a price for each model call, a bill by shop, and a purse that closes in time. | 25 minutes |
| [S07 From laptop to live](Module_8_Prove_it_run_it/S07_From_laptop_to_live/langgraph) | a substitute model, an honest sentence, a waiting room, and a health check that stays calm. | 25 minutes |
| [S08 One agent, any model](Module_8_Prove_it_run_it/S08_One_agent_any_model/langgraph) | one registry of role names, so that one entry swaps Stella's model, and a gate tries it first. | 25 minutes |
| [S09 The right model for each agent](Module_8_Prove_it_run_it/S09_The_right_model_for_each_agent/langgraph) | one model for each seat of a team, and a rule in code that calls the strong one when needed. | 25 minutes |

## The Google ADK path

| Lesson | You will build | Time |
|---|---|---|
| **Module 1: Foundations** ([worksheet](Worksheets/Worksheet_Module_1_Foundations.pdf)) | | |
| [L01 What is an AI agent?](Module_1_Foundations/L01_What_is_an_AI_agent) | a fixed path in plain code, which does the job of a small agent without a single model call. | 10 minutes |
| [L02 What can the model really do?](Module_1_Foundations/L02_What_can_the_model_really_do) | a tiny toy model that picks tokens by chance, and the code that checks what it wrote. | 20 minutes |
| [L03 How did the model learn?](Module_1_Foundations/L03_How_did_the_model_learn) | the learning step of a tiny next-word model, and a test of what a correction in a chat changes. | 15 minutes |
| [L04 How does a word become a number?](Module_1_Foundations/L04_How_does_a_word_become_a_number) | a formula for nearness, and a list of neighbors from the rows of our own tiny model. | 15 minutes |
| [L05 Attention](Module_1_Foundations/L05_Attention) | a small attention program in which no word can look into the future. | 15 minutes |
| [L06 The transformer](Module_1_Foundations/L06_The_transformer) | a two-floor transformer from finished parts, with the learned numbers of our own tiny model. | 20 minutes |
| [L07 How is an answer born?](Module_1_Foundations/L07_How_is_an_answer_born) | two clocks for an answer, and a diagnosis that says which part was slow. | 15 minutes |
| [L08 Which kind of model for which job?](Module_1_Foundations/L08_Which_kind_of_model_for_which_job) | a small test for each job, and a choice of the cheapest model that passes it. | 15 minutes |
| [L09 How does text become action?](Module_1_Foundations/L09_How_does_text_become_action) | the part of an agent that runs tool calls: check the slip, run the tool, send the result back. | 15 minutes |
| [L10 Your first agent, built twice](Module_1_Foundations/L10_Your_first_agent_built_twice/adk) | a small agent with one tool, which keeps a separate list for each conversation. | 20 minutes |
| **Module 2: One reliable agent** ([worksheet](Worksheets/Worksheet_Module_2_One_reliable_agent.pdf)) | | |
| [L11 When is the agent finished?](Module_2_One_reliable_agent/L11_When_is_the_agent_finished/adk) | two brakes for the agent loop, and a clean hand-over to a person. | 15 minutes |
| [L12 What did it just do?](Module_2_One_reliable_agent/L12_What_did_it_just_do/adk) | a receipt of one run, and a small test that keeps a repaired case repaired. | 20 minutes |
| [L13 What belongs on the counter?](Module_2_One_reliable_agent/L13_What_belongs_on_the_counter/adk) | a printout of all that the model reads, and a filter for old rule pages. | 15 minutes |
| [L14 How does it survive long work?](Module_2_One_reliable_agent/L14_How_does_it_survive_long_work/adk) | a note that survives a long talk, and a short counter for the model. | 20 minutes |
| [L15 Same model, better agent](Module_2_One_reliable_agent/L15_Same_model_better_agent/adk) | a check in code that holds back a reply without the order number. | 20 minutes |
| [L16 The model proposes, the harness decides](Module_2_One_reliable_agent/L16_The_model_proposes_the_harness_decides/adk) | a guard before the refund tool, and a check of the sentence "Done!". | 20 minutes |
| [L17 An agent that works through the night](Module_2_One_reliable_agent/L17_An_agent_that_works_through_the_night/adk) | an outer loop around an agent, with a checker that the agent cannot change. | 20 minutes |
| [L18 Practice 1: Stella is broken](Module_2_One_reliable_agent/L18_Practice_1_Stella_is_broken/adk) | a repaired agent: a clear error, a brake, a rule in code and a checked claim. The project of module 2. | 25 minutes |
| **Module 3: Designing agents** ([worksheet](Worksheets/Worksheet_Module_3_Designing_agents.pdf)) | | |
| [L19 From "we need an agent" to a clear job](Module_3_Designing_agents/L19_From_we_need_an_agent_to_a_clear_job) | a one-page brief for a job that you know, with a small program that looks for gaps in it. | 20 minutes |
| [L20 From the job to a design](Module_3_Designing_agents/L20_From_the_job_to_a_design/adk) | a table with one level of autonomy for each action, and the rule that reads it before a tool runs. | 15 minutes |
| [L21 Patterns with a fixed path](Module_3_Designing_agents/L21_Patterns_with_a_fixed_path/adk) | a sorter that puts each letter into a tray, and desks with their own rules and tools. | 20 minutes |
| [L22 Patterns with an open path](Module_3_Designing_agents/L22_Patterns_with_an_open_path/adk) | a writer and a judge that work in a circle, with a rule page, a limit, and the best letter at the end. | 20 minutes |
| [L23 When a person must say yes](Module_3_Designing_agents/L23_When_a_person_must_say_yes/adk) | an agent that prepares a refund, waits for a person, and never takes silence for a yes. | 20 minutes |
| [L24 Practice 2: an agent for a hospital](Module_3_Designing_agents/L24_Practice_2_an_agent_for_a_hospital/adk) | a toy desk for appointments where certain words always bring a person. Not for real patients. | 25 minutes |
| **Module 4: Tools and connections** ([worksheet](Worksheets/Worksheet_Module_4_Tools_and_connections.pdf)) | | |
| [L25 Good tools](Module_4_Tools_and_connections/L25_Good_tools/adk) | two tool labels that a model can tell apart, a small result, and an error that says what to do. | 15 minutes |
| [L26 Systems you don't own](Module_4_Tools_and_connections/L26_Systems_you_dont_own/adk) | one place that repeats a failed web call, with rules for when to wait and when to stop. | 15 minutes |
| [L27 How to never pay twice](Module_4_Tools_and_connections/L27_How_to_never_pay_twice/adk) | a refund tool that pays once, even if the bank gives no answer and the agent tries again. | 25 minutes |
| [L28 One plug for every tool: MCP](Module_4_Tools_and_connections/L28_One_plug_for_every_tool_MCP/adk) | an agent that gets its order tool from a server, over MCP, instead of from a copy in its own code. | 20 minutes |
| [L29 Build an MCP server](Module_4_Tools_and_connections/L29_Build_an_MCP_server/adk) | a small MCP server with one tool, one page and one ready question, and the agent that uses it. | 25 minutes |
| [L30 Agents that see, click and speak](Module_4_Tools_and_connections/L30_Agents_that_see_click_and_speak/adk) | the checks between a value that was read in a photo and anything that happens with it. | 15 minutes |
| [L31 Practice 3: connect Stella to three systems](Module_4_Tools_and_connections/L31_Practice_3_connect_Stella_to_three_systems/adk) | one agent with three kinds of connection: an MCP server, a small tool of your own, and an old website. | 25 minutes |
| **Module 5: Knowledge** ([worksheet](Worksheets/Worksheet_Module_5_Knowledge.pdf)) | | |
| [L32 Finding by meaning](Module_5_Knowledge/L32_Finding_by_meaning/adk) | a search that finds a shop page by meaning, and an answer that names its page. | 20 minutes |
| [L33 Finding the right page](Module_5_Knowledge/L33_Finding_the_right_page) | one search result out of two, one by meaning and one by exact words. | 15 minutes |
| [L34 How good is the search?](Module_5_Knowledge/L34_How_good_is_the_search) | recall, precision and MRR in a few lines, and a choice of what to repair. | 20 minutes |
| [L35 Search like a detective](Module_5_Knowledge/L35_Search_like_a_detective/adk) | a search that checks its own result, tries other words, and knows when to stop. | 20 minutes |
| [L36 The answer is wrong](Module_5_Knowledge/L36_The_answer_is_wrong/adk) | one filter that stands in front of the search, for rights, dates and labels. | 20 minutes |
| [L37 When the answer is between the pages](Module_5_Knowledge/L37_When_the_answer_is_between_the_pages/adk) | a walk over a small map, from an order to a battery recall, with a page for each step. | 20 minutes |
| [L38 Build a graph and keep it alive](Module_5_Knowledge/L38_Build_a_graph_and_keep_it_alive/adk) | the rules that keep a small map honest: join by number, end with a date, promise nothing. | 20 minutes |
| [L39 What is worth remembering?](Module_5_Knowledge/L39_What_is_worth_remembering/adk) | a rule for memory cards: what may be written down, and what comes back. | 20 minutes |
| [L40 Which memory is true?](Module_5_Knowledge/L40_Which_memory_is_true/adk) | memory that follows a move, keeps customers apart, and can delete. | 20 minutes |
| [L41 Practice 4: the messy archive](Module_5_Knowledge/L41_Practice_4_the_messy_archive/adk) | the module project: a warranty check that plans its search over a messy archive. | 25 minutes |
| **Module 6: Teams** ([worksheet](Worksheets/Worksheet_Module_6_Teams.pdf)) | | |
| [L42 One agent or a team?](Module_6_Teams/L42_One_agent_or_a_team/adk) | a fair match between one agent and a team of four, with a table and a decision. | 20 minutes |
| [L43 Who is the boss?](Module_6_Teams/L43_Who_is_the_boss/adk) | a small rule that ends the ping-pong between two desks. | 15 minutes |
| [L44 Build a research team](Module_6_Teams/L44_Build_a_research_team/adk) | a research desk with three helpers and a report that names its gaps. | 20 minutes |
| [L45 Asking another company: A2A](Module_6_Teams/L45_Asking_another_company_A2A/adk) | the A2A door of a repair company: its sign, its question, and what may leave. | 25 minutes |
| [L46 MCP goes down, A2A goes across](Module_6_Teams/L46_MCP_goes_down_A2A_goes_across/adk) | the way through silence: a deadline, a look, the same case number, and a person. | 20 minutes |
| [L47 The protocol family](Module_6_Teams/L47_The_protocol_family) | one decision page for six protocols, checked by a small program. | 15 minutes |
| [L48 Practice 5: a supply chain of three companies](Module_6_Teams/L48_Practice_5_a_supply_chain_of_three_companies/adk) | the module project: an order across three companies where no dollar leaves too early. | 25 minutes |
| **Module 7: Trust** ([worksheet](Worksheets/Worksheet_Module_7_Trust.pdf)) | | |
| [L49 The letter that gives orders](Module_7_Trust/L49_The_letter_that_gives_orders/adk) | a reader without tools that reads the mail, so that Stella sees only a small checked form. | 20 minutes |
| [L50 Several doors, not one](Module_7_Trust/L50_Several_doors_not_one/adk) | two doors for a shop agent: one that only marks, and one with a rule in code before each tool. | 20 minutes |
| [L51 If your agent runs code](Module_7_Trust/L51_If_your_agent_runs_code/adk) | a small practice box that runs strange code apart, without keys, with a time limit and honest tests. | 20 minutes |
| [L52 Who are you?](Module_7_Trust/L52_Who_are_you/adk) | the check at the door of an orders server, so that only one good pass opens it. | 20 minutes |
| [L53 What may you do?](Module_7_Trust/L53_What_may_you_do/adk) | one question at the data that stops Sam from reading Ana's order, and the right answer to 401 and 403. | 15 minutes |
| [L54 Who acts for whom?](Module_7_Trust/L54_Who_acts_for_whom/adk) | a pass with two names, so that Stella opens a file only if she may and the person may. | 20 minutes |
| [L55 Who answers when an agent is wrong?](Module_7_Trust/L55_Who_answers_when_an_agent_is_wrong/adk) | a stop switch that code checks before each tool, and a record for each decision. | 20 minutes |
| [L56 Practice 6: attack Stella, then defend her](Module_7_Trust/L56_Practice_6_attack_Stella_then_defend_her/adk) | the module project: one small Stella with four defenses against four harmless attacks. | 25 minutes |
| [S01 The OWASP Top 10 for AI agents](Module_7_Trust/S01_The_OWASP_Top_10_for_AI_agents/adk) | five small closings in one agent, one for each of five questions. | 25 minutes |
| [S03 The security map of your agent](Module_7_Trust/S03_The_security_map_of_your_agent/adk) | the floor plan of a small agent as data, and guards for three open doors. | 25 minutes |
| **Module 8: Prove it, run it** ([worksheet](Worksheets/Worksheet_Module_8_Prove_it_run_it.pdf)) | | |
| [L57 How do you know your agent works?](Module_8_Prove_it_run_it/L57_How_do_you_know_your_agent_works/adk) | a test card that turns red when Stella's refund goes wrong. | 20 minutes |
| [L58 Can a model give grades?](Module_8_Prove_it_run_it/L58_Can_a_model_give_grades/adk) | a fair test of a judge: two numbers for each judge, and a better card. | 20 minutes |
| [L59 What can ten numbers say?](Module_8_Prove_it_run_it/L59_What_can_ten_numbers_say/adk) | a test that runs each case three times and gives you two honest numbers. | 15 minutes |
| [L60 What wakes you at night?](Module_8_Prove_it_run_it/L60_What_wakes_you_at_night/adk) | a record and one alarm that notice an empty shelf, also when every light is green. | 20 minutes |
| [L61 What does a solved case cost?](Module_8_Prove_it_run_it/L61_What_does_a_solved_case_cost/adk) | a cheaper case: the same five calls and the same answer for almost half the price. | 15 minutes |
| [L62 Put Stella online](Module_8_Prove_it_run_it/L62_Put_Stella_online/adk) | a small web door in front of Stella that asks four questions before the model hears anything. | 20 minutes |
| [L63 The answer arrives while it is written](Module_8_Prove_it_run_it/L63_The_answer_arrives_while_it_is_written/adk) | a screen that shows progress at once, and then only checked sentences. | 20 minutes |
| [L64 The power goes out at step 14](Module_8_Prove_it_run_it/L64_The_power_goes_out_at_step_14/adk) | a case that survives a power cut: it goes on at step 14 and pays once. | 25 minutes |
| [L65 A calm release](Module_8_Prove_it_run_it/L65_A_calm_release/adk) | a safe way from version 11 to version 12: shadow, comparison, small share, and the way back. | 20 minutes |
| [L66 Practice 7: Stella got worse overnight](Module_8_Prove_it_run_it/L66_Practice_7_Stella_got_worse_overnight/adk) | your own detective work: three causes found, repaired one by one, and three alarms. | 25 minutes |
| [L67 LangGraph or ADK?](Module_8_Prove_it_run_it/L67_LangGraph_or_ADK/adk) | one refund case in both frameworks, and your own choice with two reasons. | 25 minutes |
| [L68 Final build: the whole restaurant](Module_8_Prove_it_run_it/L68_Final_build_the_whole_restaurant/adk) | a whole evening of Stella that works from the first message to the last. | 25 minutes |
| [S04 Evals in the pipeline](Module_8_Prove_it_run_it/S04_Evals_in_the_pipeline/adk) | three test cards, and a gate that can say no. | 25 minutes |
| [S05 OpenTelemetry for your agent](Module_8_Prove_it_run_it/S05_OpenTelemetry_for_your_agent/adk) | one trace through two programs, and a repair that the trace points to. | 20 minutes |
| [S06 FinOps for AI agents](Module_8_Prove_it_run_it/S06_FinOps_for_AI_agents/adk) | a label and a price for each model call, a bill by shop, and a purse that closes in time. | 25 minutes |
| [S07 From laptop to live](Module_8_Prove_it_run_it/S07_From_laptop_to_live/adk) | a substitute model, an honest sentence, a waiting room, and a health check that stays calm. | 25 minutes |
| [S08 One agent, any model](Module_8_Prove_it_run_it/S08_One_agent_any_model/adk) | one registry of role names, so that one entry swaps Stella's model, and a gate tries it first. | 25 minutes |
| [S09 The right model for each agent](Module_8_Prove_it_run_it/S09_The_right_model_for_each_agent/adk) | one model for each seat of a team, and a rule in code that calls the strong one when needed. | 25 minutes |

## Interview rooms

The interview questions of the series, as a self-test without code.

| Room | Questions | Time |
|---|---|---|
| [I01 How these interviews work](Interview_Rooms/I01_How_these_interviews_work) | 8 | about 10 minutes |
| [I02 The model itself: LLM and transformer](Interview_Rooms/I02_The_model_itself_LLM_and_transformer) | 20 | about 30 minutes |
| [I03 Agents, loop, context, harness](Interview_Rooms/I03_Agents_loop_context_harness) | 23 | about 35 minutes |
| [I04 Design, patterns, tools, safe actions](Interview_Rooms/I04_Design_patterns_tools_safe_actions) | 23 | about 35 minutes |
| [I05 MCP, A2A, teams](Interview_Rooms/I05_MCP_A2A_teams) | 25 | about 40 minutes |
| [I06 RAG, graphs, memory](Interview_Rooms/I06_RAG_graphs_memory) | 20 | about 30 minutes |
| [I07 Security, identity, governance](Interview_Rooms/I07_Security_identity_governance) | 22 | about 35 minutes |
| [I08 Evaluation, cost, production, frameworks](Interview_Rooms/I08_Evaluation_cost_production_frameworks) | 32 | about 50 minutes |
| [I09 It worked yesterday](Interview_Rooms/I09_It_worked_yesterday) | 20 | about 30 minutes |
| [I10 System design 1: bank and hospital](Interview_Rooms/I10_System_design_1_bank_and_hospital) | 23 | about 35 minutes |
| [I11 System design 2: supply chain, research, coding](Interview_Rooms/I11_System_design_2_supply_chain_research_coding) | 27 | about 40 minutes |


## How a task works

Every folder has the name of its video. Inside, `start.py` runs from the first second, but something is missing. You do one
to four TODOs, and `python check.py 10` tells you what works and gives you one hint. `solution.py` is our way to do it, and
"The code, explained" says why. The long version, with one task from start to end: [docs/HOW_A_TASK_WORKS.md](docs/HOW_A_TASK_WORKS.md).

`python check.py --progress` shows what you have built so far. It stays on your computer.

## More pages

- [Interview rooms](Interview_Rooms): the interview questions of the series, as a self-test
- [Worksheets](Worksheets): one for each module, two pages to fill in and one page of answers
- [docs/HOW_TO_RUN.md](docs/HOW_TO_RUN.md): from zero to the first green check, and the five most common errors
- [docs/HOW_A_TASK_WORKS.md](docs/HOW_A_TASK_WORKS.md): the parts of a task, and one task from start to end
- [docs/SECURITY_MAP.md](docs/SECURITY_MAP.md): which danger is taught in which lesson
- [docs/PRODUCTION_CHECKLIST.md](docs/PRODUCTION_CHECKLIST.md): one page to check before the first real customer
- [docs/WORDS.md](docs/WORDS.md): the words of the course, in plain words, each with our kitchen picture
- [docs/REAL_MODEL.md](docs/REAL_MODEL.md): put a real model in the place of the script
- [docs/API_KEYS.md](docs/API_KEYS.md): ways to get a key, or to run a model on your own computer

## What this is, and what it isn't

The shop, its customers and its bank are invented. The code around the model is real and tested: every solution passes its
checks with the versions in the requirements files. How clever a real model is, these tasks do not show. The code is made for
learning. Before you use it for real money or real people, it needs more: a database, a login, and people who watch it.

## Help

Something does not run? First look at [the five most common errors](docs/HOW_TO_RUN.md#the-five-most-common-errors). Then open
an issue on GitHub, with the number of the lesson, your path, and the text that you see. Never paste a key.

## License

The code and the texts are under the [MIT license](LICENSE). Copyright (c) 2026 Aelsha Innovations.
The name AELSHA and the logo are not part of that license. Please don't use them for your own project without written
permission.
