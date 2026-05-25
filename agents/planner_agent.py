from agents.llm import llm


def planner_agent(topic):

    prompt = f"""
    You are a research planning expert.

    Break this topic into:

    1. Core research areas
    2. Keywords
    3. Related subtopics
    4. Important methods

    Topic:
    {topic}
    """

    response = llm.invoke(prompt)

    return response.content