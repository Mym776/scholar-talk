import { useState } from "react";
import axios from "axios";
import "./App.css";

export default function App() {
  const [query, setQuery] = useState("");
  const [report, setReport] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSearch = async () => {
    if (!query) return;
    setLoading(true);
    setReport("");

    try {
      const res = await axios.get("http://localhost:5000/api/search", {
        params: { query }
      });
      setReport(res.data.report);
    } catch (err) {
      console.error(err);
      setReport("Error fetching report");
    }

    setLoading(false);
  };

  return (
    <div className="container">
      <h1 className="title">📚 Scholar AI Search</h1>

      <div className="search-box">
        <input
          className="search-input"
          type="text"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Enter your query..."
        />
        <button className="search-button" onClick={handleSearch}>
          {loading ? "Searching..." : "Search"}
        </button>
      </div>

      {report && (
        <div className="report-card">
          <h2>📄 Research Report</h2>
          <p>{report}</p>
        </div>
      )}
    </div>
  );
}