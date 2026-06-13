from ddgs import DDGS

def researcher_agent(query):
    results = []

    try:
        with DDGS() as ddgs:
            search_results = ddgs.text(query, max_results=5)

            for result in search_results:
                results.append(
                    f"""
Title: {result.get('title', 'N/A')}
Body: {result.get('body', 'N/A')}
Link: {result.get('href', 'N/A')}
"""
                )

        return "\n".join(results)

    except Exception as e:
        return f"Error: {e}"