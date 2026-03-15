import asyncio
import requests
import arxiv

MCP_SERVER = "http://127.0.0.1:8000"
AGENT_NAME = "search_agent"

async def run_search_agent():
    while True:
        task = requests.get(f"{MCP_SERVER}/get_task/{AGENT_NAME}").json()
        data = task.get("data")

        if not data:
            continue

        topic = task["data"]["topic"]
        papers = []
        search = arxiv.Search(query=topic, max_results=5, sort_by=arxiv.SortCriterion.Relevance)
        for result in search.results():
            papers.append({
                "title": result.title,
                "authors": [a.name for a in result.authors],
                "summary": result.summary,
                "url": result.entry_id
            })

        # Send results to next agent
        requests.post(f"{MCP_SERVER}/send_task", json={
            "agent": task["response_queue"],
            "data": {"papers": papers},
            "response_queue": "citation_agent"  # next in chain
        })

if __name__ == "__main__":
    asyncio.run(run_search_agent())