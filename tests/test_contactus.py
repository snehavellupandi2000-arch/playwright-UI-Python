

import pytest

from pages.contactus import contact

@pytest.mark.smoke
def test_contact_form(page):
    obj = contact(page)
    obj.contact_form_filling()