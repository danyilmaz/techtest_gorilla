import re
from urllib.parse import urlparse

import requests
from requests.exceptions import ConnectionError, InvalidSchema, MissingSchema

from scraper.exceptions import MalformedUrlException


class Crawler:
    def __init__(self, url):
        self.url = url
        self.parsed_url = urlparse(url)
        if (
            not self.parsed_url.scheme in ["http", "https"]
            or self.parsed_url.netloc == ""
        ):
            raise MalformedUrlException(f"Invalid url: {url}")
        self.original_domain = self.parsed_url.netloc
        self.found_urls = {}

    def _make_fully_qualified_url(self, url):
        if urlparse(url).netloc == "":
            url = f"{self.parsed_url.scheme}://{self.original_domain}{url}"
        return url

    def crawl(self, current_url=None):
        if current_url is None:
            current_url = self.url

        current_url = self._make_fully_qualified_url(current_url)
        try:
            response = requests.get(current_url)
        except (MissingSchema, ConnectionError, InvalidSchema) as err:
            print(f"{current_url} -> {err.__class__.__name__}: {err}")
            return

        urls = re.findall(r'href=[\'"]?([^\'" >]+)', response.text)
        self.found_urls[response.url] = urls

        for url in urls:
            fully_qualified_url = self._make_fully_qualified_url(url)
            if (
                urlparse(fully_qualified_url).netloc == self.original_domain
                and fully_qualified_url not in self.found_urls.keys()
            ):  # Same domain, keep going
                self.crawl(fully_qualified_url)

        return self.found_urls
