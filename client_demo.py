import requests
import time

MCP_SERVER = "http://127.0.0.1:8000"

topic = input("Enter research topic: ")

# Submit task to Search Agent
requests.post(f"{MCP_SERVER}/send_task", json={
    "agent": "search_agent",
    "data": {"topic": topic},
    "response_queue": "summarizer_agent"
})

# Poll for final report from Synthesizer Agent
while True:
    task = requests.get(f"{MCP_SERVER}/get_task/client").json()
    if task["data"] and "report" in task["data"]:
        print("\n=== Research Report ===\n")
        print(task["data"]["report"])
        break
    time.sleep(2)