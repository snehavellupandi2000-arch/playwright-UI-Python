import pytest

from pages.country import country


@pytest.mark.smoke
def test_select_country(page):
    obj = country(page)
    obj.country_selection()