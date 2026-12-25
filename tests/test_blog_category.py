
import pytest

from pages.blog import blog


@pytest.mark.smoke
def test_catogory(page):
    obj = blog(page)
    obj.category_options_clicking()
