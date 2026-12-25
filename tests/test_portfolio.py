
import pytest

from pages.portfolio import Portfolio

@pytest.mark.smoke
def test_portfolio(page):
    obj = Portfolio(page)
    obj.portfolio_click()