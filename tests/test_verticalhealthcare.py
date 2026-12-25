import pytest

from pages.verticals import verticals

@pytest.mark.smoke
def test_healthcare(page):
    obj = verticals(page)
    obj.healthcare_options_clicking()