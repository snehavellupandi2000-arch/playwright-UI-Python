
from playwright.sync_api import expect


class trading:

    def __init__(self, page):
        self.page = page

        self.verticals = page.locator('(//a[text()="Verticals"])[1]')
        
        #trading
        self.trading = page.locator('//strong[text()="Trading"]')
        self.stock_trade = page.locator('(//a[text()="Stock Trading"])[1]')


        self.userauth = self.page.locator('(//div[@class="cm-content-wrapper"])[1]')
        self.pageaccess = self.page.locator('(//div[@class="cm-content-wrapper"])[2]')
        self.stockmaintain = self.page.locator('(//div[@class="cm-content-wrapper"])[3]')
        self.marketanalysis = self.page.locator('(//div[@class="cm-content-wrapper"])[4]')
        self.pushnotification = self.page.locator('(//div[@class="cm-content-wrapper"])[5]')
        self.eodchart = self.page.locator('(//div[@class="cm-content-wrapper"])[6]')
        self.list=[self.userauth, self.pageaccess, self.stock_trade, self.marketanalysis, self.pushnotification, self.eodchart]

    def stocktrading_hover(self):
        for card in self.list:
            self.verticals.hover()
            self.trading.hover()
        # Hover over the card
            card.hover()
            self.page.wait_for_timeout(2000)