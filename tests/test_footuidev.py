import pytest

from pages.footers import footer


@pytest.mark.smoke
def test_ui_development(page):
    obj = footer(page)
    obj.ui_development_clicking()

