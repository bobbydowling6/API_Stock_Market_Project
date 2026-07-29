import os
import requests
import yfinance as yf
from dotenv import load_dotenv
from requests.exceptions import RequestException
import datetime

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), ".env"))
NEWS_API_KEY = os.getenv("THE_NEWS_API_KEY") or os.getenv("The_NEWS_API_KEY") or os.getenv("NEWS_API_KEY")


def create_session() -> requests.Session:
    """Create a requests session that respects the environment's proxy settings."""
    session = requests.Session()
    session.trust_env = True
    session.headers.update({"User-Agent": "Mozilla/5.0"})
    return session


def summarize_response_data(label: str, response: requests.Response) -> str:
    """Return a compact, human-readable summary of an API response."""
    content_type = response.headers.get("Content-Type") or response.headers.get("content-type", "")
    text = (response.text or "").strip()

    if not text:
        return "Empty response body."

    if "json" in content_type.lower():
        try:
            data = response.json()
        except ValueError:
            return f"JSON parsing failed. Preview: {text[:180]}"

        if isinstance(data, dict):
            if "articles" in data and isinstance(data.get("articles"), list):
                articles = data["articles"]
                titles = [article.get("title", "Untitled") for article in articles[:3] if article]
                return f"{len(articles)} article(s) found. Sample titles: {' | '.join(titles) if titles else 'N/A'}"

            if "chart" in data:
                chart_result = data.get("chart", {}).get("result", [])
                if chart_result:
                    result = chart_result[0]
                    timestamps = result.get("timestamp", [])
                    quotes = result.get("indicators", {}).get("quote", [{}])[0]
                    closes = [value for value in quotes.get("close", []) if value is not None]
                    if closes:
                        return (
                            f"Chart data points: {len(timestamps)}; "
                            f"latest close: {closes[-1]:.2f}; range: {min(closes):.2f} to {max(closes):.2f}"
                        )
                return "Chart response received without usable data."

            keys = list(data.keys())[:6]
            return f"JSON object with keys: {', '.join(keys)}"

        if isinstance(data, list):
            return f"JSON array with {len(data)} item(s)."

        return f"JSON value of type {type(data).__name__}."

    if len(text) <= 180:
        return text

    return text[:180].rstrip() + "..."


def print_response_details(label: str, response: requests.Response) -> None:
    """Print the method, URI, status code, reason, headers, and a compact data summary for an HTTP response."""
    request = getattr(response, "request", None)

    print(f"=== {label} ===")
    print(f"Method: {request.method if request else 'N/A'}")
    print(f"URI: {request.url if request else 'N/A'}")
    print(f"Status Code: {response.status_code}")
    print(f"Reason: {response.reason}")

    print("Request Headers:")
    if request:
        for key, value in request.headers.items():
            print(f"  {key}: {value}")
    else:
        print("  N/A")

    print("Response Headers:")
    key_headers = {
        "Content-Type": response.headers.get("Content-Type") or response.headers.get("content-type"),
        "Content-Length": response.headers.get("Content-Length"),
    }
    for key, value in key_headers.items():
        if value:
            print(f"  {key}: {value}")
    if not any(key_headers.values()):
        print("  N/A")

    print("Response Summary:")
    print(f"  {summarize_response_data(label, response)}")


def demo_httpbin(session: requests.Session) -> None:
    """Show how httpbin.org can be used to inspect request details."""
    try:
        response = session.get("https://httpbin.org/get", params={"demo": "true"}, timeout=15)
        print_response_details("HTTPBin GET", response)
    except RequestException as exc:
        print(f"❌ HTTPBin request failed: {exc}")


def print_news_articles(articles: list[dict], label: str) -> None:
    """Print a compact list of News API results."""
    if not articles:
        print(f"No recent news articles found for {label}.")
        return

    for i, article in enumerate(articles, start=1):
        title = article.get("title", "No title")
        source = article.get("source", {}).get("name", "Unknown")
        published = article.get("publishedAt", "")[:10]
        url_value = article.get("url", "")
        print(f"\n[{i}] {title}")
        print(f"    Source: {source} | Published: {published}")
        print(f"    URL:    {url_value}")


def get_stock_dashboard(ticker: str):
    """Fetches market data and recent news for a ticker."""
    session = create_session()
    ticker = ticker.strip().upper()
    company = ticker

    print(f"=========================================")
    print(f"=== Fetching Market Data for {ticker} ===")
    print(f"=========================================")

    demo_httpbin(session)

    # 1. Fetch stock data via Yahoo Finance
    try:
        quote_url = f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
        chart_response = session.get(
            quote_url,
            params={"interval": "1d", "range": "1mo"},
            timeout=20,
            headers={"Accept": "application/json"},
        )
        print_response_details(f"Yahoo Finance Chart ({ticker})", chart_response)

        stock = yf.Ticker(ticker)
        info = stock.info
        company = info.get("longName") or info.get("longname") or info.get("shortName") or ticker
        current_price = info.get("currentPrice") or info.get("regularMarketPrice")
        currency = info.get("currency", "USD")
        previous_close = info.get("previousClose")
        market_cap = info.get("marketCap")
        year_to_day_high = info.get("fiftyTwoWeekHigh")
        year_to_day_low = info.get("fiftyTwoWeekLow")
        trailing_pe = info.get("trailingPE") or info.get("peRatio")
        forward_pe = info.get("forwardPE")

        print(f"Company Name: {company}")
        if current_price:
            print(f"Current Price: {current_price:.2f} {currency}")
            if previous_close:
                change = current_price - previous_close
                change_pct = (change / previous_close) * 100
                print(f"Daily Change:  {change:+.2f} ({change_pct:+.2f}%)")
            if market_cap:
                print(f"Market Cap:   {market_cap:,} {currency}")
            if year_to_day_high:
                print(f"52 Week High: {year_to_day_high:.2f} {currency}")
            if year_to_day_low:
                print(f"52 Week Low: {year_to_day_low:.2f} {currency}")
        else:
            print("⚠️ Could not find real-time price data. Check the ticker or try again later.")

        if trailing_pe is not None:
            print(f"Trailing PE Ratio: {trailing_pe:.2f}")
        else:
            print("Trailing PE Ratio: N/A")

        if forward_pe is not None:
            print(f"Forward PE Ratio: {forward_pe:.2f}")
        else:
            print("Forward PE Ratio: N/A")

    except Exception as e:
        print(f"❌ Error fetching stock data from yfinance: {e}")

    print("\n" + "-" * 40 + "\n")
    print(f"=== Fetching Latest News for {company.upper()} ===")

    # 2. Fetch relevant news via News API
    if not NEWS_API_KEY or NEWS_API_KEY == "YOUR_THENEWSAPI_KEY_HERE":
        print("⚠️ Please set your News API key in the .env file before running this script.")
        return

    search_terms = []
    if company and company != ticker:
        search_terms.append(company)
    search_terms.append(ticker)
    search_terms = list(dict.fromkeys(search_terms))

    url = "https://newsapi.org/v2/everything"
    try:
        for query in search_terms:
            params = {
                "apiKey": NEWS_API_KEY,
                "q": query,
                "language": "en",
                "sortBy": "publishedAt",
                "pageSize": 3,
            }
            response = session.get(url, params=params, timeout=15)
            print_response_details(f"News API ({ticker})", response)

            if response.status_code == 200:
                news_data = response.json()
                articles = news_data.get("articles", [])

                if articles:
                    print(f"\n=== News results for {query} ===")
                    print_news_articles(articles, query)
                    return

                print(f"No recent news articles found for query: {query}")
            else:
                error_text = response.text
                print(f"❌ News API Error: HTTP {response.status_code}")
                print(error_text)
                if response.status_code == 401:
                    print("ℹ️ The API key is invalid or expired. Check your NewsAPI key.")
                elif response.status_code == 429:
                    print("ℹ️ The API request was rate-limited. Try again later.")

    except Exception as e:
        print(f"❌ Error connecting to NewsAPI: {e}")


def get_business_news():
    """Fetch Business Insider articles from NewsAPI."""
    session = create_session()

    print(f"=========================================")
    print("=== Fetching Business Insider News ===")
    print(f"=========================================")

    if not NEWS_API_KEY or NEWS_API_KEY == "YOUR_THENEWSAPI_KEY_HERE":
        print("⚠️ Please set your News API key in the .env file before running this script.")
        return

    demo_httpbin(session)

    business_url = "https://newsapi.org/v2/everything"
    params = {
        "apiKey": NEWS_API_KEY,
        "q": "Business Insider",
        "domains": "businessinsider.com",
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": 3,
    }

    try:
        response = session.get(business_url, params=params, timeout=15)
        print_response_details("News API (Business Insider)", response)

        if response.status_code == 200:
            news_data = response.json()
            articles = news_data.get("articles", [])

            if not articles:
                print("No Business Insider articles found.")
                return


            for i, article in enumerate(articles, start=1):
                title = article.get("title", "No title")
                source = article.get("source", {}).get("name", "Unknown")
                published = article.get("publishedAt", "")[:10]
                url_value = article.get("url", "")
                print(f"\n[{i}] {title}")
                print(f"    Source: {source} | Published: {published}")
                print(f"    URL:    {url_value}")
        else:
            print(f"❌ News API Error: HTTP {response.status_code}")
            print(response.text)
    except RequestException as exc:
        print(f"❌ Error connecting to NewsAPI: {exc}")


if __name__ == "__main__":
    while True:
        try:
            print("Enter a stock ticker symbol to fetch its dashboard, type 'business' for Business Insider News, or 'exit' to quit: ")
            user_input = input("> ").strip()
        except EOFError:
            print("No input received. Exiting stock dashboard application. Goodbye!")
            break

        if user_input.lower() == "exit":
            print("Exiting stock dashboard application. Goodbye!")
            break

        if user_input.lower() in {"business", "businessinsider", "bi"}:
            get_business_news()
            continue

        if not user_input:
            print("Please enter a valid ticker symbol (e.g., AMD, GOOGL).")
            continue

        get_stock_dashboard(user_input)

# Have user 5 create a new post through using jsonplaceholder api once user types exit on the running terminal to exit out of stock dashboard
new_post = {
    "title": "Complete API Project",
    "completed": True,
    "userId": 5,
}
try:
    user5_post = requests.post("https://jsonplaceholder.typicode.com/posts/", json=new_post, timeout=15)
    print_response_details("JSONPlaceholder POST /posts", user5_post)

    created_post = user5_post.json()
    print("Created post summary:")
    print(f"  ID: {created_post.get('id', 'N/A')}")
    print(f"  Title: {created_post.get('title', 'N/A')}")
    print(f"  Completed: {created_post.get('completed', 'N/A')}")
    print(f"  User ID: {created_post.get('userId', 'N/A')}")
except RequestException as exc:
    print(f"❌ JSONPlaceholder POST request failed: {exc}")