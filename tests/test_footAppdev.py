import pytest

from pages.footers import footer


@pytest.mark.smoke
def test_app_development(page):
    obj = footer(page)
    obj.app_development_clicking()
