class country:
    def __init__(self, page):
        self.page = page
        self.contry_select=page.locator('//select[@id="countrySelector"]')

    def country_selection(self):
            self.contry_select.select_option("USA")
            self.contry_select.select_option("uae")
            self.page.wait_for_load_state("load")
            self.contry_select.select_option("India")
            self.page.wait_for_load_state("load")
           