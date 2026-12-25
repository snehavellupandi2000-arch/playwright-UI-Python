import pytest

from pages.technology import technology

@pytest.mark.smoke
def test_ecommerce(page):
    obj = technology(page)
    obj.ecommerce_options_clicking()

