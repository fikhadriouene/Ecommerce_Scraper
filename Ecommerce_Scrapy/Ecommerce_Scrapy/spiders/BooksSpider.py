import scrapy
from Ecommerce_Scrapy.items import BookItem

class BooksspiderSpider(scrapy.Spider):
    name = "BooksSpider"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["http://books.toscrape.com"]

    def parse(self, response):
        books = response.css("article.product_pod")
        for book in books:
            # Instanciation d'un Item basé sur QuoteItem
            item = BookItem()
            # Remplissage des champs de l'item
            item['title'] = book.css("h3 a::attr(title)").get()
            item['price'] = book.css("small.author::text").get()
            item['rating'] = book.css("a.tag::text").getall()
            item['description'] = book.css("a.tag::text")

            yield item
    