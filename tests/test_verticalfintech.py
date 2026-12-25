import pytest

from pages.verticals import verticals


@pytest.mark.smoke
def test_fintech(page):
    obj = verticals(page)
    obj.fintech_options_clicking()


