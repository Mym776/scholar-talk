// src/api/searchApi.js
export const fetchSearchResults = async (query) => {
  try {
    const response = await fetch(`http://localhost:5000/api/search?q=${query}`);
    const data = await response.json();
    return data.results; // Assuming the results are in data.results
  } catch (error) {
    console.error("Error fetching search results:", error);
    return [];
  }
};