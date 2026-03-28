"""
Google News RSS scraping pipeline for stock market sentiment analysis.

THIS FILE IS DEPRECATED - Use pipeline_news.py instead for the modular implementation.

Historical reference only. The pipeline has been refactored into:
  - rss_fetcher.py   (RSS fetching and query generation)
  - cleaner.py       (Data cleaning and deduplication)
  - mapper.py        (Company/ticker mapping)
  - pipeline_news.py (Main orchestrator)

To run the pipeline:
    python pipeline_news.py
"""
