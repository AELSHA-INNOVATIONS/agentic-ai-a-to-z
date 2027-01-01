# Security map: which danger is taught where?

Look for a danger, open the lesson, then do its practice task. "Taught" means: explained, with a defense. "Named" means: you
hear what it is, not how to solve it in depth. "Left out" means: on purpose, with a place where you can read more.

Lessons have the letter L, specials the letter S. To check a practice task, type its number, for example `python check.py 50`
or `python check.py S03`. The four rooms (front door, workroom, back door, the wall) come from special S03. They are our own
order, not a standard. State of the series: December 29, 2026. No list is complete, and this is no legal advice.

| Danger | Where taught | Practice | How deep |
|---|---|---|---|
| **The method** | | | |
| You don't know your own dangers (threat modeling) | S03; first steps in L49 | S03 | taught |
| Twenty official names (OWASP list for LLM apps 2026, and list for agents) | S01 | S01 | taught |
| Attack your own agent before others do (red team) | L51, L56 | L56 | taught |
| **Front door: what comes in** | | | |
| Prompt injection, written by the user | L49, L50 | L50 | taught |
| Prompt injection, hidden in a mail or a page | L49, L56 | L49 | taught |
| Private data, a stranger's text and a way out in one agent | L49 | L49 | taught |
| Jailbreak (breaking the model's own safety rules) | L49 | none | named |
| Orders hidden in a photo or on a screen | L30, S03 | L30 | taught |
| Orders hidden in sound | L30 | none | named |
| A copied voice on the telephone | L30, S03 | none | taught, short |
| A filter that stops good customers or misses bad ones | L50 | L50 | taught |
| A customer in danger, an emergency | L24, S03 | L24 | taught |
| Insults, threats, hate, dangerous instructions | S03 | none | taught, short |
| Calls without a login | L52, L62 | L62 | taught |
| A flood of questions, huge questions | L62 | L62 | taught, only at the door of the app |
| False news from another system (webhook without signature) | L26 | none | taught, short |
| **Workroom: rights, identity, parts** | | | |
| Too many tools, too many rights (excessive agency) | L16, S01 | L16 | taught |
| Wrong amount, wrong order: a tool used in a harmful way | L16, L27 | L27 | taught |
| Paying twice after an error or a crash | L27, L64 | L64 | taught |
| An action that a person must approve | L20, L23 | L23 | taught |
| People click yes without reading | L23, S01 | none | taught |
| People trust a sure voice too much | S01, L55 | none | taught, short |
| "Done!", but nothing was done | L11, L16 | L11 | taught |
| A false, old or stolen pass | L52 | L52 | taught |
| One customer sees another customer's order | L53 | L53 | taught |
| Another person's session ID | L62 | L62 | taught |
| Two customers at the same time, one shared variable | L64 | none | taught, short |
| The agent lends its rights to somebody (confused deputy) | L54 | L54 | taught |
| A pass that is handed on to the next service | L54, L68 | L68 | taught |
| An agent with a person's password, or one key for all | S03, L54 | S03 | taught |
| An old agent whose rights nobody removed | S03 | S03 | taught, short |
| Keys in the prompt, in the box or in the container | L51, L63 | L51 | taught |
| Strange code runs with your rights | L51 | L51 | taught |
| A tool with a lying label (tool poisoning) | L54, L56 | L56 | taught |
| A label that changes after your yes | L29, L54 | L29 | taught |
| A false or changed model, data set or package (supply chain) | S01, L54 | none | taught, short |
| "Are we affected?" (parts list, SBOM, AIBOM) | S03 | none | taught, short |
| **Workroom: what the agent knows** | | | |
| A false note in the memory (memory poisoning) | L40, L56 | L56 | taught |
| A false or old page among the documents | L36, S01 | L36 | taught; pages made false on purpose only in S01 |
| The search opens pages that this user may not see | L36 | L36 | taught |
| Attacks on the search index (embeddings) | L32, L40, S01 | none | named |
| One customer's notes in another customer's chat | L40 | L40 | taught |
| Data that comes back after deleting | L40 | L40 | taught |
| Notes about health, and guesses about people | L39 | L39 | taught |
| An answer without support, invented facts | L32, L36 | L36 | taught |
| **Back door: what goes out** | | | |
| A tool that is sent to inside addresses (SSRF) | S03; for the sandbox in L51 | S03 | taught |
| Data leaves through an allowed address | L51, L56 | none | taught |
| Data leaves inside a link or a picture address | L49, L50, S03 | S03 | taught |
| Private addresses in an answer | L50, L63 | L63 | taught |
| A web page or a database obeys the agent's text | S01 | S01 | taught |
| Strangers learn the hidden instructions | S01 | none | named |
| Secrets that a model learned from training texts | S03 | none | taught, short |
| What the model provider does with your texts | S03; own house or provider in L08 | none | taught, short |
| Data that must stay in one country | L63 | none | taught, short |
| Private data in logs and traces | L55, S03 | none | taught, short |
| An agent that clicks "buy" | L30, L31 | L31 | taught |
| **Other agents and partners** | | | |
| A false sign at the door (agent card) | L45, L48 | L48 | taught |
| A partner's answer that gives orders | L46, L56 | L56 | taught |
| A partner learns more than it needs | L46, L48 | L45 | taught |
| A partner's stolen key | L54 | none | taught |
| One mistake travels from agent to agent | S01 | none | taught, short |
| An agent pays without a signed yes | L47 | L47 | named |
| **The wall: when it goes wrong** | | | |
| Endless loops and a growing bill | L11, L16, L61 | L11 | taught |
| An agent that leaves its task (rogue agent) | S01, L55 | L55 | taught, short |
| No way to stop it | L55, S03 | L55 | taught |
| Nobody can say who decided, and why | L55 | L55 | taught |
| The first hour after an attack | S03; parts in L40, L54 | none | taught |
| All lights are green, and the agent helps nobody | L60 | L60 | taught |
| A change makes the agent worse | L57, L65 | L65 | taught |
| A new model behind the same name | L65, L66 | L66 | taught |
| Laws and duties (EU AI Act, GDPR, DPDP Act) | L55 | none | named; ask a lawyer |
| **Left out on purpose** | | | |
| Networks, servers, data centers | S03 says where to look | none | left out: NIST Cybersecurity Framework 2.0 |
| Attacks on the training of a model | S01, S03 | none | named, then left out: MITRE ATLAS, OWASP LLM05:2026 |
| Stolen model weights | S03 | none | left out: RAND, "Securing AI Model Weights", 2024 |
| Very large floods of traffic from many computers (DDoS) | not in the series | none | left out: ask your cloud provider |

## What this table shows honestly

- Some dangers have no practice task yet: approval clicks, supply chain, parts list, provider questions, logs, the first
  hour. For these, use the questions of S03 with your own agent.
- "Taught" does not mean "solved". No known method stops prompt injection completely (L49). The lessons limit the damage.
- A practice task covers one small case of a danger, in a toy shop. It is not a test of your own system.
- A new tool is a new door. Draw it into your floor plan, and look at this table again.

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../README.md)</sub>
