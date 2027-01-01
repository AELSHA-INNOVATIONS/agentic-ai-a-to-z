# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 12: What did it just do?   LangGraph, your task: TODO 1 to 4.

What this file does: You print what Stella did, find the first wrong step, and turn the case into a test.
How to run it:       python check.py 12 langgraph --run
How to check it:     python check.py 12 langgraph
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from langchain_core.messages import SystemMessage
from langgraph.graph import START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition

from shared import SAM, answer_line, call_line, result_line, script, search_rules
from shopkit.for_langgraph import StandInModel
from shopkit.model import as_data
from shopkit.shop import get_order
from shopkit.real_model import chosen, no_mistake

llm = StandInModel(script)
RULES = "Help the customers of the lamp shop. Look up every order that they ask about."        # the rules of yesterday


def build(rules: str):
    """Stella with these rules: model, tools and the loop between them."""
    model = llm.bind_tools([get_order, search_rules])
    builder = StateGraph(MessagesState)

    def call_model(state: MessagesState):
        """The rules plus the list go to the model."""
        return {"messages": [model.invoke([SystemMessage(rules)] + state["messages"])]}

    builder.add_node("model", call_model)
    builder.add_node("tools", ToolNode([get_order, search_rules]))
    builder.add_edge(START, "model")
    builder.add_conditional_edges("model", tools_condition)
    builder.add_edge("tools", "model")
    return builder.compile()


def receipt(question: str, rules: str = RULES) -> list:
    """Runs one question and writes down what happens, line by line."""
    lines, step = [f"question: {question}"], 0
    new = {"messages": [("user", question)]}
    # "updates" hands out what each box of the graph has just added.
    for part in build(rules).stream(new, stream_mode="updates"):
        for update in part.values():
            for message in update["messages"]:
                # TODO 1: "ai" message: step += 1, then call_line(...) or answer_line(...). Else: result_line(...).
                if message.type == "ai" and not message.tool_calls:
                    lines.append(answer_line(1, message.text))
    return lines


# TODO 2: Read your receipt. Write the number of the first step that is wrong.
WRONG_STEP = 0

# TODO 3: Set NEW_RULES to RULES plus: " If the customer corrects a number, use the corrected one."
NEW_RULES = RULES

# The small tests: a name, a question, and the orders that must be looked up.
TESTS = [("two orders", "Can I still give A17 or A03 back?", ["A17", "A03"])]
# TODO 4: Append Sam's case to TESTS: the name "corrected number", SAM, and the list of orders to look up.


def looked_up(question: str, rules: str) -> list:
    """Which orders did Stella look up for this question?"""
    receipt(question, rules)
    return [args["order_id"] for line in llm.seen[-1] for name, args in line.calls if name == "get_order"]


def run_tests(rules: str) -> dict:
    """Name of each test -> did it pass with these rules?"""
    return {name: looked_up(question, rules) == orders for name, question, orders in TESTS}


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 12: What did it just do?\n")
    print(*receipt(SAM), sep="\n")
    wrong = any(args == {"order_id": "A71"} for line in llm.seen[-1] for _, args in line.calls)
    if not chosen():
        print(f"\nFirst wrong step: {WRONG_STEP or '?'}")
    elif wrong:
        print("\nFirst wrong step: the call for A71, a number that Sam took back.")
    else:
        print("\nIn this run she did not look up A71.")
    red = False
    for label, rules in (("Old rules", RULES), ("New rules", NEW_RULES)):
        results = run_tests(rules)
        red = red or not all(results.values())
        marks = [f"{name} {'green' if ok else 'RED'}" for name, ok in results.items()]
        print(f"{label}: {', '.join(marks)}")
    no_mistake(wrong or red)              # the line only when nothing above is wrong


if __name__ == "__main__":
    main()
