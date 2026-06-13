from config import llm

def planner_agent(topic):

    prompt = f"""
    Break the following research topic into
    exactly 5 research tasks.

    Topic:
    {topic}

    Return only the tasks.
    One task per line.
    No numbering.
    No bullet points.
    """

    response = llm.invoke(prompt)

    tasks = [
        task.strip()
        for task in response.content.split("\n")
        if task.strip()
    ]

    return tasks