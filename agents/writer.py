from config import llm

def writer_agent(topic, research_data):

    prompt = f"""
    You are a professional research analyst.

    Topic:
    {topic}

    Research Data:
    {research_data}

    Generate a structured report with:

    1. Executive Summary
    2. Key Findings
    3. Benefits
    4. Challenges
    5. Future Trends
    6. Conclusion

    Write in a professional manner.
    """

    response = llm.invoke(prompt)

    return response.content