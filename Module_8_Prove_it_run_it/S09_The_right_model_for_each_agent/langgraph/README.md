# Special: The right model for each agent

- **Your path:** LangGraph
- **You will build:** one model for each seat of a team, and a rule in code that calls the strong one when needed.
- **Time:** 25 minutes
- **You need:** lesson 10 (an agent). The video "The right model for each agent" tells the story.

Stella, the agent of Emily's lamp shop, leads a team: one helper looks up orders, one writes the answer. All run on the
biggest model, also the one that only reads Sam's order number. Which seat needs what?

## Steps

1. Run `start.py`. "From all big, one seat changed" shows four equal lines: nothing is changed yet.
2. **TODO 1:** Change one seat at a time. Now read the table.
3. **TODO 2:** Write the mixed team down, with a reason, and give the orders helper its own seat.
4. **TODO 3:** A rule in code: every order number of the message is in the plan.
5. **TODO 4:** Ask the strong model only when the rule says no. Run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository. The table needs some seconds.

```
python check.py S09 langgraph --run      run your start.py
python check.py S09 langgraph            check your work
```

## What you should see

When all four TODOs are done:

```
Special: The right model for each agent
(what the models can do, their prices and times are invented)

all big                    solved 20/20   bill $1.92   per solved $0.096   16.0 s
all small                  solved 12/20   bill $0.12   per solved $2.010    3.0 s

From all big, one seat changed:
   lead: small             solved 14/20   bill $0.96   per solved $1.354    9.0 s
   orders: small           solved 20/20   bill $1.25   per solved $0.062   11.2 s
   writer: small           solved 18/20   bill $1.64   per solved $0.424   14.0 s
   writer: middle          solved 20/20   bill $1.70   per solved $0.085   14.5 s

Your registry:
   lead    big     its plan steers all
   orders  small   one clear look-up
   writer  middle  tone matters
   strong  big     when the small one fails
your team                  solved 20/20   bill $1.03   per solved $0.051    9.7 s
small leader first         solved 20/20   bill $0.28   per solved $0.014    4.5 s
   cases that went up to the strong model: 6
Seats that ran on another model: none
```

## Hints

<details><summary>Hint for TODO 2</summary>

There are two places: `REGISTRY` at the top, and the line in `team` that builds the orders helper.
</details>

<details><summary>Hint for TODO 3</summary>

`numbers(message)` gives a list. Make a set of it, and ask if it is inside `planned`.
</details>

## Go further

Give the writer a cascade too: what could code check in an answer to a complaint? Count the cases that go up. To try
real models, read [docs/REAL_MODEL.md](../../../docs/REAL_MODEL.md). It costs money at the provider.

## What this shows, and what it doesn't

The method is real: one seat at a time, the price per solved case, and a rule that sends hard cases up. The three models
are small scripts. What they can do, their prices, their times and the price of a person are all invented, so don't
learn the numbers. It counts calls, a real bill counts tokens. It doesn't count the prompt cache, and it has no judge.
With real models, take more cases and run each one several times.

**With a real model:** all seats are your one model, so the table says nothing about the three sizes. Use the script: about 1,000 calls start only with `--long`, and with ADK the run can stop because the model keeps calling tools.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The registry of seats

```python
# role: (model, why). Written down in one place, so that the next test starts from here.
REGISTRY = {"lead": ("big", "its plan steers all"), "orders": ("small", "one clear look-up"),
            "writer": ("middle", "tone matters"), "strong": ("big", "when the small one fails")}
```

**What it does:** it names a model and a reason for each seat. **Why the reason:** the next test starts from it.
**Without it:** somebody changes a model, and nobody knows why it was there.

### 2. One seat at a time

```python
def one_seat(role: str, model: str) -> dict:
    """The all-big team with one seat changed."""
    return ALL_BIG | {role: model}            # one change, so you know what did it
```

**What it does:** it makes a copy of the team with one change. **Why one:** then you know what made the result better or
worse. **Without it:** two changes, and you guess.

### 3. Each agent gets its own model

```python
def team(models: dict, middleware=()):
    """A leader and two helpers. The helpers are tools of the leader."""
    # Each seat gets its own model. A copied line easily keeps the leader's model.
    orders = create_agent(connect(models["orders"]), tools=[get_order], system_prompt=RULES["orders"])
    writer = create_agent(connect(models["writer"]), system_prompt=RULES["writer"])

    @tool
    def ask_orders(request: str) -> str:
        """Facts about one order."""
        return last_words(orders, request)

    @tool
    def ask_writer(request: str) -> str:
        """Write the answer for the customer."""
        return last_words(writer, request)

    return create_agent(connect(models["lead"]), tools=[ask_orders, ask_writer], system_prompt=RULES["lead"],
                        middleware=list(middleware))
```

`create_agent` wants a model each time. The easy mistake is a copied line with the leader's model.

**What it does:** the seat decides the model. **Why:** a clear look-up does not need the big one. **Without it:** you pay
the big price in places where you did not plan it.

### 4. The rule

```python
def complete(message: str, planned: set) -> bool:
    """A rule in code: does the plan name every order that the customer named?"""
    return set(numbers(message)) <= planned
```

**What it does:** it compares the numbers in the message with the numbers in the plan. **Why code:** it costs no call and
answers the same way each time. **Without it:** a forgotten order reaches Sam as a half answer.
It sees a missing number. It cannot see a plan that is wrong in another way.

### 5. Small first, then the strong one

```python
def small_first(strong):
    """The cascade: the leader's own model first, the strong one if the plan is not complete."""
    @wrap_model_call
    def rule(request, handler):
        """Looks at each answer of the leader."""
        answer = handler(request)
        if any(isinstance(m, ToolMessage) for m in request.messages):
            return answer                     # only the plan is checked
        planned = set(numbers(" ".join(str(call["args"].get("request")) for call in answer.result[0].tool_calls)))
        if not complete(request.messages[0].text, planned):
            answer = handler(request.override(model=strong))   # the same question, the strong model
        return answer
    return rule
```

A middleware stands around each call of the leader. `request.override` sends the same question to another model.

**What it does:** the strong model is asked only after a failed check. **Why:** most cases never need it. **Without it:**
you pay the strong one always, or you lose the hard cases. A case that goes up pays twice.

</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**3. Each agent gets its own model**

```python
def team(models: dict, lead=None):
    """A leader and two helpers. lead: a model object, if it is not just the seat's model."""
    # Each seat gets its own model. Without a model line, a helper silently takes the leader's.
    orders = Agent(name="orders", mode="single_turn", model=connect(models["orders"]),
                   description="Facts about one order.", instruction=RULES["orders"], tools=[get_order])
    writer = Agent(name="writer", mode="single_turn", model=connect(models["writer"]),
                   description="Writes the answer for the customer.", instruction=RULES["writer"])
    return Agent(name="stella", model=lead or connect(models["lead"]), instruction=RULES["lead"],
                 sub_agents=[orders, writer])
```

A helper without a model line takes the model of its boss. No error, no warning.

**5. Small first, then the strong one**

```python
class SmallFirst(BaseLlm):
    """The cascade. To ADK this is one model: the first one tries, the strong one repairs."""
    first: BaseLlm
    strong: BaseLlm

    async def generate_content_async(self, request, stream=False):
        """One answer, checked in code."""
        async for answer in self.first.generate_content_async(request):
            pass
        if not request_has_results(request) and not complete(first_text(request), planned(answer)):
            async for answer in self.strong.generate_content_async(request):
                pass                          # the same question, the strong model
        yield answer
```

A model that holds two models. To the agent it looks like one.

`request_has_results` and `planned` stand in `stand_in_adk.py`: did the helpers answer already, and which order numbers
are in the leader's plan? `answer` holds the last reply of the model that was asked.

**What is different**

LangGraph has a ready place around each model call, the middleware. In ADK, this task wraps the two models in a class of
its own. In LangGraph a helper cannot be built without a model. In ADK it can, and then it takes its boss's model.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
