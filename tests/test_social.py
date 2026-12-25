import  pytest

from pages.social  import  socialmedia
@pytest.mark.smoke
def test_socialmedia(page):
    obj = socialmedia(page)
    obj.socialmediapageclick()