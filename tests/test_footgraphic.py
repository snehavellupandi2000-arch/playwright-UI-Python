import pytest

from pages.footers import footer


@pytest.mark.smoke
def test_graphic_development(page):
    obj = footer(page)
    obj.graph_development_clicking()
