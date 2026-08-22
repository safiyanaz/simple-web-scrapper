# Books Scraper

A Scrapy spider that crawls [Books to Scrape](https://books.toscrape.com/) and pulls the title, price, and URL for every book across all pages.

This was a learning project to practice building a web scraper (project setup → selectors → spider → pagination).

## What it does

1. Crawls the site starting from the homepage
2. Extracts title, price, and URL for each book
3. Follows "next page" links until it's scraped the whole site
4. Prints the results to the console

## Tech stack

- **Python**
- **Scrapy** — crawling and scraping framework

## Status

No database hooked up yet — data just prints to console for now. Planning to add MongoDB storage next.

## What I learned

- Setting up a Scrapy project and spider from scratch
- Using CSS selectors to extract data from HTML
- Handling pagination by following links recursively

## Possible next steps

- Store scraped data in MongoDB
- Add deduplication so re-running doesn't create duplicates
- Add basic tests