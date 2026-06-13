from config import llm

def reviewer_agent(report):

    prompt = f"""
    You are a senior editor.

    Review the report below.

    Improve:

    - Clarity
    - Grammar
    - Structure
    - Professional tone

    Report:

    {report}

    Return the improved version only.
    """

    response = llm.invoke(prompt)

    return response.content