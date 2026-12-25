import pytest

from pages.footers import footer

@pytest.mark.smoke
def test_web_development(page):
    obj = footer(page)
    obj.web_development_clicking()

