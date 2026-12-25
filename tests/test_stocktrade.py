

import pytest

from pages.trading import trading

@pytest.mark.smoke
def test_stock_trading(page):
    obj = trading(page)
    obj.stocktrading_hover()

