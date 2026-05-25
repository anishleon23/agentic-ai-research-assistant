import arxiv

from agents.relevance_agent import check_relevance


def search_papers(topic, max_results=20):

    client = arxiv.Client()

    search = arxiv.Search(
        query=topic,
        max_results=max_results,
        sort_by=arxiv.SortCriterion.Relevance
    )

    filtered_papers = []

    for result in client.results(search):

        title = result.title
        summary = result.summary

        relevance = check_relevance(
            topic,
            title,
            summary
        )

        if "YES" in relevance.upper():

            filtered_papers.append({
                "title": title,
                "summary": summary,
                "pdf_url": result.pdf_url,
                "authors": [a.name for a in result.authors]
            })

    return filtered_papers