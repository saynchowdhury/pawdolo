---
name: research
description: Conducts deep research on any topic using the Tavily API.
---

# Research Skill

This skill allows the agent to perform comprehensive research on any topic, providing structured results with citations.

## Usage

Use the Tavily API to search and synthesize information.

### Configuration

Ensure the `TAVILY_API_KEY` is set in your environment or a `.env` file.

## Tools

### Search
Searches the web for relevant information.
- Endpoint: `https://api.tavily.com/search`
- Method: POST
- Body: `{ "api_key": "YOUR_API_KEY", "query": "YOUR_QUERY", "search_depth": "advanced" }`

### Research
Synthesizes research from multiple sources.
- Endpoint: `https://api.tavily.com/research`
- Method: POST
- Body: `{ "api_key": "YOUR_API_KEY", "query": "YOUR_QUERY" }`
