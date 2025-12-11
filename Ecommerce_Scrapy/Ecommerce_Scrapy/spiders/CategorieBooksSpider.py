import scrapy


class CategoriebooksspiderSpider(scrapy.Spider):
    name = "CategorieBooksSpider"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["http://books.toscrape.com"]

    def parse(self, response):
        pass
