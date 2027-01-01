# From laptop to live: one page

For the special "From laptop to live". Print it. Beside each line, write who **tried** it, and on which day.
**Tried** means: somebody really did it, on a quiet day. A plan that nobody has tried is only a wish.

## The words on this page

| Word | What it means |
|---|---|
| Box | A container: your program with everything that it needs to run |
| Fingerprint | The long number that names exactly one built box (its "digest") |
| Live, test shop | Live: real customers use it. Test shop: a copy with invented data |
| Gate | An automatic stop: a change goes on only if the test cases pass |
| Shadow | The new version works beside the old one, and nobody sees its answers |
| Small table | Only a few real customers get the new version first |
| Vault | A safe store for keys and passwords (a "secret manager") |
| State | Everything that must not get lost: talks, open cases, saved questions |

## Before the first customer

| Done | What | Tried by, on |
|---|---|---|
| | **One box, one road, two people** | |
| [ ] | Each change takes the same road: quick checks, box, test shop, gate, shadow, small table, all customers | |
| [ ] | The box is built once. The box that was tested goes live (same fingerprint) | |
| [ ] | One version number stands for prompt, tools, model (its full name, never "latest"), search index and code | |
| [ ] | Going forward to a new version needs two people | |
| [ ] | Going back to the old version needs one person, and this person has done it once | |
| | **Three shops: own keys, invented data** | |
| [ ] | Laptop, test shop and live each have their own keys, from a vault | |
| [ ] | Real customer data is only in live, never on a laptop or in the test shop | |
| [ ] | Servers and rights are written as code (for example Terraform): the same files for test and live, with other values | |
| | **State outside, old cases tried** | |
| [ ] | State is kept outside the box. A stopped box loses nothing | |
| [ ] | Cases that were opened before the change still work with the new version | |
| [ ] | Three health checks: "started?", "ready for work?", "alive?". "Alive" never asks the model: if it did, a silent provider would restart good boxes again and again | |
| | **100 customers at once, tried** | |
| [ ] | 100 customers at once (or your own busiest moment, or more): each gets an answer or an honest sentence, nobody sees an error | |
| [ ] | You know how much the model provider allows per minute, and you count it for all boxes together | |
| [ ] | A budget that stops the spending, not only an alarm that reports it | |
| | **The substitute, tried** | |
| [ ] | A failed call is tried again in one place only. Retries in two places multiply | |
| [ ] | A second model stands ready, and it has passed the same test cases | |
| [ ] | You tried it with an error answer **and** with a dead line (no answer at all). Not every tool switches for both | |
| [ ] | If you may not send customer data to the second provider, don't | |
| [ ] | If no model answers: a sentence that a person wrote, and the question is really saved | |
| | **One page for the night, tried** | |
| [ ] | The first move for each alarm is written down (below) | |
| [ ] | Each risky action (such as refunds) has its own off switch, which works without a new release | |
| [ ] | A list of all places that hold data of a customer, for the day when somebody asks you to delete it | |

## The first move protects. It doesn't explain.

| Alarm | First move |
|---|---|
| The model doesn't answer | Look: is the substitute working? If not, switch to it |
| Many more cases go to people than usual | Was something changed today? Then go back to the old version |
| The cost jumps | Stop the spending of this one feature (close its budget) |
| A wrong refund | Switch off refunds, and only refunds |
| A customer reads somebody else's data | Stop the agent, and call its owner now, at any hour |

The next morning: look for the cause, write one new test case, and put today's date on this page.

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../README.md)</sub>
