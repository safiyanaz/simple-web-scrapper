import scrapy
from books.items import BooksItem


class BookSpider(scrapy.Spider):
    name = "book"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["https://books.toscrape.com/"]

    def parse(self, response):
        """
        1. Find all books on current page & iterates over each book. 
        2. creates BooksItem instance and gets info  
        3. It assigns these values to the respective fields of your BooksItem and then yields the item instance to the item pipeline.
        """
        for book in response.css("article.product_pod"):
            item = BooksItem()
            item["url"] = book.css("h3 a::attr(href)").get()
            item["title"] = book.css("h3 a::attr(title)").get()
            item["price"] = book.css("p.price_color::text").get()
            yield item #yield keeps results vs returning them, allows more requests&responses concurrently


        next_page = response.css("li.next a::attr(href)").get()
        if next_page:
            next_page_url = response.urljoin(next_page)
            yield scrapy.Request(url= next_page_url, callback=self.parse) #r