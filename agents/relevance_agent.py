from agents.llm import llm


def check_relevance(topic, title, summary):

    prompt = f"""
    You are a research paper relevance evaluator.

    Research Topic:
    {topic}

    Paper Title:
    {title}

    Paper Summary:
    {summary}

    Decide whether this paper is highly relevant.

    Return ONLY:
    YES
    or
    NO
    """

    response = llm.invoke(prompt)

    return response.content.strip()