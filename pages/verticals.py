
class verticals:
    def __init__(self, page):
        self.page = page
        self.verticals = page.locator('(//a[text()="Verticals"])[1]')
        
        #trading
        self.trading = page.locator('//strong[text()="Trading"]')
        self.stock_trade = page.locator('(//a[text()="Stock Trading"])[1]')
        self.paper_trade = page.locator('(//a[text()="Paper Trading"])[1]')
        self.paper_trade = page.locator('(//a[text()="Paper Trading"])[1]')
        self.cfd_trade = page.locator('(//a[text()="CFD Trading"])[1]')
        self.trade_app = page.locator('(//a[@href="https://www.tranktechnologies.com/stock-trading-development-in-massachusetts"])[1]')
        self.algo_trade = page.locator('//a[text()="Algo Trading"]')
        self.custom_trade = page.locator('(//a[@href="https://www.tranktechnologies.com/custom-trading-software-development-company"])[1]')
        self.web_trade = page.locator('(//a[text()="Web Portal Trading"])[1]')
        self.trading_options=[self.trading,self.stock_trade,self.paper_trade, self.cfd_trade,self.trade_app,self.algo_trade,self.custom_trade,self.web_trade]
        
        #Retail and Ecommerce
        self.retail_ecom=page.locator('//strong[text()="Retail and Ecommerce"]')
        #self.ecom_web=page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-web-development-company-in-india"])[1]')
        self.ecom_dev=page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-app-development"])[1]')
        self.retail_options=[self.retail_ecom, self.ecom_dev]
        
        #healthcare
        self.health=page.locator('//li[@data-id="healthcare"]')
        self.diet=page.locator('(//a[@href="https://www.tranktechnologies.com/diet-and-nutrition-app-developement"])[1]')
        self.tracking=page.locator('(//a[@href="https://www.tranktechnologies.com/health-tracking-app"])[1]')
        self.health_options=[self.health, self.diet, self.tracking]

        #fintech
        self.fintech=page.locator('//li[@data-id="fintech"]')
        self.pos=page.locator('(//a[@href="https://www.tranktechnologies.com/pos-software-development-company"])[1]')
        self.crypto=page.locator('(//a[@href="https://www.tranktechnologies.com/cryptocurrency-mobile-app-development-company"])[1]')
        self.fintech_options=[self.crypto, self.pos]

        #customApp
        self.customApp=page.locator('//li[@data-id="customApp"]')
        self.desktop=page.locator('(//a[@href="https://www.tranktechnologies.com/desktop-application-development-company"])[1]')
        self.hrm=page.locator('(//a[@href="https://www.tranktechnologies.com/hrm-application-development-company"])[1]')
        self.travel=page.locator('(//a[@href="https://www.tranktechnologies.com/travel-mobile-app-development-company"])[1]')
        self.dating=page.locator('(//a[@href="https://www.tranktechnologies.com/dating-app-development-company"])[1]')
        self.usacrm=page.locator('(//a[@href="https://www.tranktechnologies.com/usa/custom-crm-development-company-usa"])[1]')
        self.crm=page.locator('(//a[@href="https://www.tranktechnologies.com/custom-crm-development-company"])[1]')
        self.erp=page.locator('(//a[@href="https://www.tranktechnologies.com/erp-app-development-company"])[1]')
        self.elearn=page.locator('(//a[@href="https://www.tranktechnologies.com/e-learning-mobile-app-development-company"])[1]')
        self.realestate=page.locator('(//a[@href="https://www.tranktechnologies.com/real-estate-mobile-app-development-company"])[1]')
        self.customApp_options=[self.customApp, self.desktop, self.hrm, self.travel, self.dating, self.usacrm, self.crm, self.erp, self.elearn, self.realestate]

    def trading_options_clicking(self):
        for i in self.trading_options:
            self.verticals.hover()
            self.trading.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def retail_options_clicking(self):
        for i in self.retail_options:
            self.verticals.hover()
            self.retail_ecom.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def healthcare_options_clicking(self):
        for i in self.health_options:
            self.verticals.hover()
            self.health.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def fintech_options_clicking(self):
        for i in self.fintech_options:
            self.verticals.hover()
            self.fintech.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def customApp_options_clicking(self):
        for i in self.customApp_options:
            self.verticals.hover()
            self.customApp.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()
                
        
