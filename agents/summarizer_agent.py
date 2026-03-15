import asyncio
import requests
from gemini_utils import call_gemini

MCP_SERVER = "http://127.0.0.1:8000"
AGENT_NAME = "summarizer_agent"

async def run_summarizer_agent():
    while True:
        task = requests.get(f"{MCP_SERVER}/get_task/{AGENT_NAME}").json()
        data = task.get("data")

        if not data:
            continue

        papers = task["data"]["papers"]
        summaries = []
        for paper in papers:
            summary_text = call_gemini(
                prompt=f"Summarize this academic abstract concisely:\n\n{paper['summary']}",
                max_tokens=100
            )
            summaries.append({"title": paper["title"], "summary": summary_text})

        requests.post(f"{MCP_SERVER}/send_task", json={
            "agent": task["response_queue"],
            "data": {"summaries": summaries},
            "response_queue": "synthesizer_agent"
        })

if __name__ == "__main__":
    asyncio.run(run_summarizer_agent())