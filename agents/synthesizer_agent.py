import asyncio
import requests
from gemini_utils import call_gemini

MCP_SERVER = "http://127.0.0.1:8000"
AGENT_NAME = "synthesizer_agent"

async def run_synthesizer_agent():
    while True:
        task = requests.get(f"{MCP_SERVER}/get_task/{AGENT_NAME}").json()
        data = task.get("data")

        if not data:
            continue

        summaries = task["data"]["summaries"]
        text = "\n".join([f"{s['title']}: {s['summary']}" for s in summaries])

        report = call_gemini(
            prompt=f"Generate a structured research report including trends, insights, and research gaps from these papers:\n\n{text}",
            max_tokens=300
        )

        # For client demo, store in a response queue or return
        requests.post(f"{MCP_SERVER}/send_task", json={
            "agent": "client",
            "data": {"report": report},
            "response_queue": ""
        })

if __name__ == "__main__":
    asyncio.run(run_synthesizer_agent())