from typing import TypedDict

from langgraph.graph import StateGraph, END

from tools.arxiv_tool import search_papers
from tools.pdf_tool import download_pdf
from tools.parser_tool import extract_text_from_pdf

from agents.planner_agent import planner_agent
from agents.summary_agent import summarize_paper
from agents.gap_agent import find_research_gaps


class GraphState(TypedDict):
    topic: str
    plan: str
    papers: list
    pdf_paths: list
    extracted_texts: list
    summaries: list
    gaps: str


# NODE 1
def planner_node(state):

    plan = planner_agent(
        state["topic"]
    )

    return {
        "plan": plan
    }


# NODE 2
def search_node(state):

    papers = search_papers(
        state["topic"]
    )

    return {
        "papers": papers
    }


# NODE 3
def download_node(state):

    pdf_paths = []

    for paper in state["papers"]:

        try:

            path = download_pdf(
                paper["pdf_url"]
            )

            pdf_paths.append(path)

        except Exception as e:

            print(f"Download failed: {e}")

    return {
        "pdf_paths": pdf_paths
    }


# NODE 4
def parser_node(state):

    texts = []

    for path in state["pdf_paths"]:

        try:

            text = extract_text_from_pdf(path)

            texts.append(text)

        except Exception as e:

            print(f"Parsing failed: {e}")

    return {
        "extracted_texts": texts
    }


# NODE 5
def summary_node(state):

    summaries = []

    for text in state["extracted_texts"]:

        try:

            summary = summarize_paper(text)

            summaries.append(summary)

        except Exception as e:

            print(f"Summary failed: {e}")

    return {
        "summaries": summaries
    }


# NODE 6
def gap_node(state):

    gaps = find_research_gaps(
        state["summaries"]
    )

    return {
        "gaps": gaps
    }


workflow = StateGraph(GraphState)

workflow.add_node("planner", planner_node)
workflow.add_node("search", search_node)
workflow.add_node("download", download_node)
workflow.add_node("parser", parser_node)
workflow.add_node("summary", summary_node)
workflow.add_node("gap", gap_node)

workflow.set_entry_point("planner")

workflow.add_edge("planner", "search")
workflow.add_edge("search", "download")
workflow.add_edge("download", "parser")
workflow.add_edge("parser", "summary")
workflow.add_edge("summary", "gap")

workflow.add_edge("gap", END)

app = workflow.compile()