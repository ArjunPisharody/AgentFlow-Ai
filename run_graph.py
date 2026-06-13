from graph_workflow import graph

topic = input(
    "Enter research topic: "
)

result = graph.invoke(
    {
        "topic": topic
    }
)

print(
    result["final_report"]
)