import pytest

from pages.technology import technology

@pytest.mark.smoke
def test_mobileApp(page):
    obj = technology(page)
    obj.mobileApp_options_clicking()
