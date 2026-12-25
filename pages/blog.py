class blog:
    def __init__(self, page):
        self.page = page
        self.blog=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/"])[1]')
        self.appDev=page.locator('//a[@href="/blog/category/app-development/"]')
        self.webDev=page.locator('//a[@href="/blog/category/web-development/"]')
        self.software=page.locator('//a[@href="/blog/category/software-development/"]')
        self.digital=page.locator('//a[@href="/blog/category/digital-marketing/"]')
        self.email=page.locator('//a[@href="/blog/category/email-marketing/"]')
        self.ai=page.locator('//a[@href="/blog/category/artificial-intelligence/"]')
        self.ui=page.locator('//a[@href="/blog/category/ui-ux-design/"]')
        self.blog_list=[self.appDev, self.webDev, self.software, self.digital, self.email, self.ai, self.ui]
        #categories
        self.AppDev=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/app-development/"])[2]')
        self.crmDev=page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/crm-development/"]')
        self.ecom_dev=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/ecommerce-development/"])[5]')
        self.digital_marketing=page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/digital-marketing/"]')
        self.email_market=page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/email-marketing/"]')
        self.artificial_inteligence=page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/artificial-intelligence/"]')
        self.content_market=page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/content-marketing/"]')
        self.graphic_design=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/graphic-design/"])[3]')
        self.it=page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/software-it-company/"]')
        self.software_dev=page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/software-development/"]')
        self.ui_ux=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/ui-ux-design/"])[5]')
        self.web_dev=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/web-development/"])[5]')
        self.categories_list=[self.AppDev, self.artificial_inteligence, self.content_market, self.crmDev, self.digital_marketing, self.ecom_dev, self.email_market, self.graphic_design, self.it, self.software_dev, self.ui_ux, self.web_dev]

    def blog_options_clicking(self):
        for i in self.blog_list:
            self.blog.click()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()
            self.page.go_back()

    def category_options_clicking(self):
        for i in self.categories_list:
            self.blog.click()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()
            self.page.go_back()