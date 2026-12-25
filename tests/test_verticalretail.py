import pytest

from pages.verticals import verticals


@pytest.mark.smoke
def test_retail(page):
    obj = verticals(page)
    obj.retail_options_clicking()
