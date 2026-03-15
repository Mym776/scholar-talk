// server.js
import express from "express";
import axios from "axios";

const app = express();
const MCP_SERVER = "http://127.0.0.1:8000";

// parse JSON bodies
app.use(express.json());

// API endpoint to handle search
app.get("/api/search", async (req, res) => {
  const query = req.query.query;

  if (!query) {
    return res.status(400).json({ error: "Query parameter is required" });
  }

  try {
    // 1️⃣ Send the query to the planner agent via MCP
    await axios.post(`${MCP_SERVER}/send_task`, {
      agent: "planner",
      data: { query },
      response_queue: "client"
    });

    // 2️⃣ Poll the client queue for the final report
    const startTime = Date.now();
    let report = null;
    const timeout = 30000; // 30 seconds

    while (Date.now() - startTime < timeout) {
      try {
        const resp = await axios.get(`${MCP_SERVER}/get_task/client`);
        const data = resp.data.data;

        if (data && data.report) {
          report = data.report;
          break;
        }
      } catch (err) {
        console.error("Error polling MCP:", err.message);
      }

      // wait 1 second before next poll
      await new Promise(r => setTimeout(r, 1000));
    }

    // 3️⃣ Return the result (or timeout message)
    if (report) {
      res.json({ query, report });
    } else {
      res.json({ query, report: "No report generated (timeout)" });
    }

  } catch (err) {
    console.error("Error communicating with MCP:", err.message);
    res.status(500).json({ error: "Error communicating with MCP" });
  }
});

app.listen(5000, () => {
  console.log("Express server running on port 5000");
});