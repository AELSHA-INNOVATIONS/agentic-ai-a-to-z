# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L09 trains: the model only writes a request; your code checks it, runs it and sends the result back by ID."""
from shopkit.checks import check, equal

WORKS_NOW = "Your program runs the tool calls of a model, and a wrong call can't break it."


def slip(name, **args):
    """One tool call, like a model writes it."""
    return {"id": "call_9", "name": name, "args": args}


@check("A wrong slip is told what is wrong",
       hint='TODO 1: label = LABELS.get(slip["name"]). Then compare set(slip["args"]) with set(label["takes"]).')
def wrong(task):
    for bad in (slip("delete_shop"), slip("get_order"), slip("pay", order_id="A17", amount="forty")):
        text = task.check_slip(bad)
        assert text.startswith("error:"), f"check_slip({bad['name']} {bad['args']}) should return an error text"
    equal(task.check_slip(slip("get_order", order_id="A17")), "", "the text for a good slip")


@check("A good slip runs the tool",
       hint='TODO 2: LABELS[slip["name"]]["run"](**slip["args"])')
def runs(task):
    equal(task.run_tool(slip("get_order", order_id="A17"))["status"], "delivered on Monday", "the status of A17")


@check("Each result carries the ID of its own call, in any order",
       hint='TODO 3: take the ID from slip["id"].')
def ids(task):
    backs = [task.answer(s) for s in reversed(task.REPLY["slips"])]
    equal([back["id"] for back in backs], ["call_3", "call_2", "call_1"], "the IDs of the results")


@check("A71 and an unknown tool come back as clear errors",
       hint="TODO 1 and 2: the unknown tool is stopped by your check, A71 by the shop itself.")
def errors(task):
    a71, unknown = [task.answer(s)["result"] for s in task.BAD_SLIPS]
    equal(a71, {"error": "order not found"}, "the result for A71")
    equal(unknown, "error: there is no tool called delete_shop", "the result for the unknown tool")


@check('The sentence "Done!" moves 0 dollars',
       hint="TODO 2: run only what stands in the slips. A sentence runs nothing.")
def sentence(task):
    task.main()
    equal(task.REFUNDS, [], "the refunds after main()")
