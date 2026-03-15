import asyncio
import requests

MCP_SERVER = "http://127.0.0.1:8000"
AGENT_NAME = "citation_agent"

async def run_citation_agent():
    while True:
        task = requests.get(f"{MCP_SERVER}/get_task/{AGENT_NAME}").json()
        data = task.get("data")

        if not data:
            continue
            
            

        summaries = task["data"]["summaries"]
        for s in summaries:
            s["citations"] = 100  # mock; replace with real API if desired

        requests.post(f"{MCP_SERVER}/send_task", json={
            "agent": task["response_queue"],
            "data": {"summaries": summaries},
            "response_queue": ""  # final agent
        })

if __name__ == "__main__":
    asyncio.run(run_citation_agent())