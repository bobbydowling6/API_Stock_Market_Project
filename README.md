# API Stock Market Project

This repository contains a Python-based project that demonstrates how to interact with public APIs to fetch stock market data, recent news, and inspect HTTP requests in a practical way. The main script combines multiple API sources to create a simple interactive stock dashboard experience.

## Project Overview

The project is designed to:
- Accept a stock ticker symbol from the user
- Retrieve basic market and company information from Yahoo Finance
- Fetch recent news articles related to the ticker from NewsAPI
- Demonstrate request/response inspection using httpbin.org
- Show how to make a sample POST request to JSONPlaceholder

It is a learning-focused project that highlights API integration, environment configuration, error handling, and working with real-world web services.

## What the Application Does

When you run the script, it starts an interactive terminal menu where you can:
- Enter a stock ticker such as AAPL, MSFT, or GOOGL
- View company and market-related details
- See recent news articles for that company or ticker
- Enter business to fetch Business Insider-related articles
- Type exit to leave the program

## Project Files

- stockdatanews.py - Main Python script that connects to the APIs and runs the interactive dashboard
- api_design.md - A conceptual API design document for a study tracker application
- api_documentation.md - Documentation describing the APIs used in this project
- requirements.txt - Python dependencies required for the project

## Technologies Used

- Python 3
- requests for HTTP requests
- yfinance for stock market and company data
- python-dotenv for environment variables
- NewsAPI for news retrieval
- httpbin.org for request/response inspection

## Setup

1. Create and activate a virtual environment (recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create a .env file in the project root and add your News API key:
   ```env
   NEWS_API_KEY=your_api_key_here
   ```

   The script also accepts THE_NEWS_API_KEY or The_NEWS_API_KEY as environment variable names.

## How to Run

Run the script from the project directory:

```bash
python stockdatanews.py
```

When prompted, enter a stock ticker or one of these commands:
- AAPL
- MSFT
- business
- exit

## Example Usage

```bash
$ python stockdatanews.py
Enter a stock ticker symbol to fetch its dashboard, type 'business' for Business Insider News, or 'exit' to quit:
> AAPL
```

## Notes

- Some APIs may return incomplete or no data for certain tickers, so the script handles missing values gracefully.
- The program includes basic error handling for network problems, invalid API keys, and rate limiting.
- This project is intended as an educational example of API usage and response handling rather than a production-grade financial application.

## Additional Documentation

For more detail about the API behavior and the supporting design ideas, see:
- api_documentation.md
- api_design.md
