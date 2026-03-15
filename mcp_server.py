import requests, time

MCP_SERVER = "http://127.0.0.1:8000"
AGENT_NAME = "researcher1"

while True:
    try:
        task = requests.get(f"{MCP_SERVER}/get_task/{AGENT_NAME}").json()
        data = task.get("data")
        if not data:
            # queue empty, wait longer before retry
            time.sleep(3)
            continue

        # process the task
        query = data.get("query")
        research = f"{AGENT_NAME} research result on '{query}'"
        requests.post(f"{MCP_SERVER}/send_task", json={
            "agent": "summarizer",
            "data": {"research": research},
            "response_queue": task.get("response_queue", "")
        })
        print(f"[{AGENT_NAME}] Processed query: {query}")

    except requests.exceptions.RequestException:
        # network error, retry after 3 seconds
        time.sleep(3)