import argparse
from pprint import pp

from services import Crawler

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        prog="Dan Yilmaz's tech test for Zego",
        description="This will crawl a provided url and output a list of URLs found for each page linked on that domain",
    )
    parser.add_argument("url", help="A url to crawl", type=str)
    args = parser.parse_args()
    crawler = Crawler(args.url)
    all_urls = crawler.crawl()
    pp(all_urls)
