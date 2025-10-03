import pytest

from scraper.exceptions import MalformedUrlException
from scraper.services import Crawler


@pytest.mark.parametrize(
    "url",
    [("www.no-scheme-provided.com"), ("ftp://not-a-webpage.com"), ("/local-resource/")],
)
def test_basic_validation(url):
    with pytest.raises(MalformedUrlException):
        Crawler(url)


def test_make_fully_qualified_url():
    crawler = Crawler("http://example.com")
    assert crawler._make_fully_qualified_url("/home") == "http://example.com/home"


@pytest.mark.parametrize(
    "mocked_get_request_fixture, expected_found_urls_fixture",
    [
        ("mocked_get_request_success", "expected_found_urls"),
        ("mocked_get_request_with_exception", "expected_found_urls_reduced"),
    ],
)
def test_crawl(request, mocked_get_request_fixture, expected_found_urls_fixture):
    request.getfixturevalue(mocked_get_request_fixture)
    expected_found_urls = request.getfixturevalue(expected_found_urls_fixture)
    crawler = Crawler("http://example.com")
    crawler.crawl()

    assert crawler.found_urls == expected_found_urls
