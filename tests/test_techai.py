import pytest

from pages.technology import technology

@pytest.mark.smoke
def test_artificialIntelligence(page):
    obj = technology(page)
    obj.ai_options_clicking()
