# API Documentation

This project uses a small set of public APIs and services to fetch market data, news, and demonstrate request/response handling.

## 1. httpbin.org
- Base URL: https://httpbin.org
- Authentication method: none
- Endpoints tested:
  - Method: GET
    - Path: /get
    - Description: Used to verify that the script sends headers, query parameters, and a normal request correctly.
    - Example response shape: {"args": {"demo": "true"}, "headers": {"Accept": "*/*"}, "origin": "...", "url": "https://httpbin.org/get?demo=true"}
- Rate limits observed: None observed; this is a public test endpoint.
- One thing that surprised me: The response was much more verbose than expected, but it was useful for confirming request details.

## 2. Yahoo Finance
- Base URL: https://query1.finance.yahoo.com
- Authentication method: none
- Endpoints tested:
  - Method: GET
    - Path: /v8/finance/chart/{ticker}
    - Description: Used to request chart data for a stock ticker over a recent time range.
    - Example response shape: {"chart": {"result": [{"meta": {"symbol": "AAPL"}, "timestamp": [1710000000], "indicators": {"quote": [{"close": [190.12]}]}}]}}
  - Method: GET (via the yfinance client)
    - Path: ticker metadata lookup (used indirectly through the yfinance library)
    - Description: Used to retrieve company information such as long name, current price, and market metrics.
    - Example response shape: {"longName": "Apple Inc.", "currentPrice": 190.12, "currency": "USD"}
- Rate limits observed: None directly observed during this project, but Yahoo Finance can sometimes return incomplete or empty response data when requests are blocked or rate-throttled.
- One thing that surprised me: Some tickers produced incomplete or missing price fields, so the script had to handle missing values carefully.

## 3. NewsAPI
- Base URL: https://newsapi.org/v2
- Authentication method: API key passed as a query parameter named apiKey
- Endpoints tested:
  - Method: GET
    - Path: /everything
    - Description: Used to search for recent news articles by ticker or company name.
    - Example response shape: {"status": "ok", "totalResults": 3, "articles": [{"title": "Example headline", "source": {"name": "Example Source"}, "publishedAt": "2026-07-29T00:00:00Z"}]}
  - Method: GET
    - Path: /everything?q={query}&language=en&sortBy=publishedAt&pageSize=3
    - Description: Used with a ticker such as AAPL or GOOGL to retrieve a short list of matching articles.
    - Example response shape: {"status": "ok", "totalResults": 1, "articles": [{"url": "https://example.com/news"}]}
  - Method: GET
    - Path: /everything?q=Business Insider&domains=businessinsider.com&language=en
    - Description: Used to retrieve business-news results from a specific domain.
    - Example response shape: {"status": "ok", "totalResults": 2, "articles": [{"source": {"name": "Business Insider"}}]}
- Rate limits observed: The script is prepared for HTTP 429 responses, but no rate-limit error was observed during this local test run.
- One thing that surprised me: Some searches returned no articles even when the ticker seemed valid, so the script had to try multiple search terms.

## 4. JSONPlaceholder
- Base URL: https://jsonplaceholder.typicode.com
- Authentication method: none
- Endpoints tested:
  - Method: POST
    - Path: /posts
    - Description: Used to create a new sample post for a test user.
    - Example response shape: {"id": 101, "title": "Complete API Project", "completed": true, "userId": 5}
- Rate limits observed: None observed; this service is a mock/testing API and handled the request normally.
- One thing that surprised me: The API returned a fake ID such as 101 rather than a real database-generated ID, which is expected for this mock service.
