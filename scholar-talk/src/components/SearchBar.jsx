// src/components/Search.js
import React, { useState } from 'react';
import axios from 'axios';

const Search = () => {
  const [query, setQuery] = useState(''); // For holding the search query
  const [result, setResult] = useState(null); // For holding the result from the Express API
  const [loading, setLoading] = useState(false); // For tracking loading state

  // Handle the search button click
  const handleSearch = async () => {
    if (!query) {
      alert('Please enter a query');
      return;
    }

    setLoading(true);
    
    try {
      // Call the Express server's /api/query endpoint
      const response = await axios.get('http://localhost:5000/api/query', {
        params: {
          query: query,
        },
      });

      // Set the result from the Express server (which was forwarded from FastAPI)
      setResult(response.data);
    } catch (error) {
      console.error('Error fetching data from Express server:', error);
      setResult(null);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <h2>Search for AI trends</h2>
      <input
        type="text"
        placeholder="Enter search query"
        value={query}
        onChange={(e) => setQuery(e.target.value)}
      />
      <button onClick={handleSearch} disabled={loading}>
        {loading ? 'Searching...' : 'Search'}
      </button>

      {result && (
        <div>
          <h3>Results for "{query}":</h3>
          <pre>{JSON.stringify(result, null, 2)}</pre>
        </div>
      )}
    </div>
  );
};

export default Search;