import pytest

from pages.verticals import verticals


@pytest.mark.smoke
def test_cutomApp(page):
    obj = verticals(page)
    obj.customApp_options_clicking()


