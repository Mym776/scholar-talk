// src/components/Results.jsx
import React from "react";

const Results = ({ results, loading }) => {
  if (loading) {
    return <div>Loading results...</div>;
  }

  if (results.length === 0) {
    return <div>No results found.</div>;
  }

  return (
    <div className="results">
      {results.map((result, index) => (
        <div key={index} className="result">
          <h3>{result.title}</h3>
          <p>{result.summary}</p>
          <a href={result.link} target="_blank" rel="noopener noreferrer">
            Read more
          </a>
        </div>
      ))}
    </div>
  );
};

export default Results;