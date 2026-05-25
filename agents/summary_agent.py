from agents.llm import llm


def summarize_paper(text):

    prompt = f"""
    Summarize this research paper.

    Include:
    1. Problem statement
    2. Methodology
    3. Results
    4. Limitations

    Paper:
    {text[:12000]}
    """

    response = llm.invoke(prompt)

    return response.content