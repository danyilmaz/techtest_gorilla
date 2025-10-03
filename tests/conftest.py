from copy import deepcopy

import pytest
from requests.exceptions import ConnectionError


@pytest.fixture
def page_header():
    yield (
        "<a href='/home'>Home</a>"
        "<a href='/about'>About</a>"
        "<a href='/articles'>Articles</a>"
    )


@pytest.fixture
def page_footer():
    yield (
        "<a href='www.geocities.com/webring'>Visit the webring!</a>"
        "<a href='mailto:em@il.com'>Email me</a>"
    )


@pytest.fixture
def home_page(mocker, page_header, page_footer):
    yield mocker.Mock(
        text=(f"{page_header}" "Welcome and so forth" f"{page_footer}"),
        url="http://example.com/home",
    )


@pytest.fixture
def about_page(mocker, page_header, page_footer):
    yield mocker.Mock(
        text=(f"{page_header}" "What's it all about, eh?" f"{page_footer}"),
        url="http://example.com/about",
    )


@pytest.fixture
def articles_page(mocker, page_header, page_footer):
    yield mocker.Mock(
        text=(
            f"{page_header}"
            "<a href='/articles/2025/09/30/stab-your-friends'>Learn to fence, stab your friends!</a>"
            "<a href='/articles/2025/09/25/brew-wine'>Make your own wine out of wet fruit and time!</a>"
            f"{page_footer}"
        ),
        url="http://example.com/articles",
    )


@pytest.fixture
def articles_fencing(mocker, page_header, page_footer):
    yield mocker.Mock(
        text=(
            f"{page_header}"
            "<a href='https://www.the1595club.com/'>The 1595 Club</a>"
            f"{page_footer}"
        ),
        url="http://example.com/articles/2025/09/30/stab-your-friends",
    )


@pytest.fixture
def articles_homebrew(mocker, page_header, page_footer):
    yield mocker.Mock(
        text=(
            f"{page_header}"
            "Just get fruit wet and yeasty, then leave it for a bit before you drink the run-off #marketing"
            f"{page_footer}"
        ),
        url="http://example.com/articles/2025/09/25/brew-wine",
    )


@pytest.fixture
def mocked_get_request_success(
    mocker, home_page, about_page, articles_page, articles_fencing, articles_homebrew
):
    yield mocker.patch(
        "src.scraper.services.requests.get",
        side_effect=[
            home_page,
            about_page,
            articles_page,
            articles_fencing,
            articles_homebrew,
        ],
    )

@pytest.fixture
def mocked_get_request_with_exception(
    mocker, home_page, about_page, articles_page, articles_fencing, articles_homebrew
):
    yield mocker.patch(
        "src.scraper.services.requests.get",
        side_effect=[
            home_page,
            ConnectionError,  # Instead of an about page, we get an error
            articles_page,
            ConnectionError,  # Instead of an about page, we get an error
            articles_fencing,
            ConnectionError,  # Instead of an about page, we get an error
            articles_homebrew,
            ConnectionError,  # Instead of an about page, we get an error
        ],
    )

@pytest.fixture
def expected_found_urls():
    yield{
        "http://example.com/home": [
            "/home",
            "/about",
            "/articles",
            "www.geocities.com/webring",
            "mailto:em@il.com",
        ],
        "http://example.com/about": [
            "/home",
            "/about",
            "/articles",
            "www.geocities.com/webring",
            "mailto:em@il.com",
        ],
        "http://example.com/articles": [
            "/home",
            "/about",
            "/articles",
            "/articles/2025/09/30/stab-your-friends",
            "/articles/2025/09/25/brew-wine",
            "www.geocities.com/webring",
            "mailto:em@il.com",
        ],
        "http://example.com/articles/2025/09/30/stab-your-friends": [
            "/home",
            "/about",
            "/articles",
            "https://www.the1595club.com/",
            "www.geocities.com/webring",
            "mailto:em@il.com",
        ],
        "http://example.com/articles/2025/09/25/brew-wine": [
            "/home",
            "/about",
            "/articles",
            "www.geocities.com/webring",
            "mailto:em@il.com",
        ],
    }

@pytest.fixture
def expected_found_urls_reduced(expected_found_urls):
    expected_found_urls_reduced = deepcopy(expected_found_urls)
    expected_found_urls_reduced.pop("http://example.com/about")
    yield expected_found_urls_reduced
