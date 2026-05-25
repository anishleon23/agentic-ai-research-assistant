from agents.llm import llm


def find_research_gaps(summaries):

    prompt = f"""
    Analyze these research summaries.

    Find:
    1. Research gaps
    2. Missing areas
    3. Future work opportunities
    4. Novel research ideas

    Summaries:
    {summaries}
    """

    response = llm.invoke(prompt)

    return response.content