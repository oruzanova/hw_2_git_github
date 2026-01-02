import pytest
from selenium import webdriver


@pytest.mark.google
def test_open_the_website_google():
    driver = webdriver.Chrome()
    url = 'https://www.google.com/'
    driver.get(url)

    assert driver.title == 'Google'
    assert driver.current_url == url


@pytest.mark.github
def test_open_the_website_github():
    driver = webdriver.Chrome()
    url = 'https://github.com/'
    driver.get(url)

    assert 'GitHub' in driver.title
    assert driver.current_url == url
    assert 'You can’t perform that action at this time.' in driver.page_source








