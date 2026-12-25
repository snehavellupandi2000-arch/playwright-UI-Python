import pytest

from pages.verticals import verticals

@pytest.mark.smoke
def test_trading(page):
    obj = verticals(page)
    obj.trading_options_clicking()

