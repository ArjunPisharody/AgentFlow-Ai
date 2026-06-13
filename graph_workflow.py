from typing import TypedDict
from langgraph.graph import StateGraph, END

from agents.planner import planner_agent
from agents.researcher import researcher_agent
from agents.writer import writer_agent
from agents.reviewer import reviewer_agent
class AgentState(TypedDict):
    topic: str
    tasks: list
    research: str
    report: str
    final_report: str
def planner_node(state):

    tasks = planner_agent(
        state["topic"]
    )

    return {
        "tasks": tasks
    }
def research_node(state):

    research_results = ""

    for task in state["tasks"]:

        result = researcher_agent(task)

        research_results += (
            f"\nTASK:\n{task}\n"
            f"\nRESULT:\n{result}\n"
        )

    return {
        "research": research_results
    }
def writer_node(state):

    report = writer_agent(
        state["topic"],
        state["research"]
    )

    return {
        "report": report
    }
def reviewer_node(state):

    final_report = reviewer_agent(
        state["report"]
    )

    return {
        "final_report": final_report
    }
builder = StateGraph(AgentState)

builder.add_node(
    "planner",
    planner_node
)

builder.add_node(
    "research",
    research_node
)

builder.add_node(
    "writer",
    writer_node
)

builder.add_node(
    "reviewer",
    reviewer_node
)

builder.set_entry_point("planner")

builder.add_edge(
    "planner",
    "research"
)

builder.add_edge(
    "research",
    "writer"
)

builder.add_edge(
    "writer",
    "reviewer"
)

builder.add_edge(
    "reviewer",
    END
)

graph = builder.compile()