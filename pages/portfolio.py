class Portfolio:
    def __init__(self, page):
        self.page = page
        self.portfolio = self.page.locator('//a[@href="https://www.tranktechnologies.com/portfolio"]')

        self.icshomework = self.page.locator('//a[@href="https://www.icshomework.in/"]')
        self.wingshome = self.page.locator('//a[@href="https://www.wingspharma.com/"]')
        self.arena = self.page.locator('//a[@href="https://arenasonipat.com/"]')
        self.home360 = self.page.locator('//a[@href="https://home360stores.com/"]')
        self.cordscable = self.page.locator('//a[@href="https://cordscable.tranktechnologies.com/"]')
        self.clubmeetings = self.page.locator('(//a[text()="View More"])[5]')
        self.portfolio_list = [self.icshomework, self.wingshome, self.arena, self.home360, self.cordscable]

    

    def portfolio_click(self):
        self.portfolio.click()
        self.clubmeetings.click()
        self.page.wait_for_timeout(5000)
        self.clubmeetings.click()
        for a in self.portfolio_list:
            with self.page.context.expect_page() as new_page_info:
                a.click()
            new_tab = new_page_info.value
            new_tab.wait_for_load_state("load")
            new_tab.close()