
class footer:
    def __init__(self, page):
        self.page = page

        # Web
        self.web=page.locator('//a[text()="Web Development"]')
        self.cms=page.locator('//a[@href="https://www.tranktechnologies.com/custom-web-portal-development-company"]')
        self.ecommerce=page.locator('//a[@href="https://www.tranktechnologies.com/cms-website-development-company"]')
        self.customweb=page.locator('//a[@href="https://www.tranktechnologies.com/custom-web-portal-development-company"]')
        self.web_options=[self.web, self.cms, self.ecommerce, self.customweb]
        # UI/UX
        self.mobile_app_design = page.locator('//a[@href="https://www.tranktechnologies.com/mobile-app-design-company"]')
        self.responsive_web_design = page.locator('//a[@href="https://www.tranktechnologies.com/responsive-web-design-company"]')
        self.brand_identity_design = page.locator('//a[@href="https://www.tranktechnologies.com/brand-identity-design-services-company"]')
        self.ui_ux_list = [self.mobile_app_design, self.responsive_web_design, self.brand_identity_design]

        # Apps
        self.app_development = page.locator('(//a[@href="https://www.tranktechnologies.com/app-development-company"])[1]')
        self.ios_mobile_app_development = page.locator('//a[@href="https://www.tranktechnologies.com/ios-mobile-app-development-company"]')
        self.android_mobile_app_development = page.locator('//a[@href="https://www.tranktechnologies.com/android-mobile-app-development-company"]')
        self.progressive_web_app_development = page.locator('//a[@href="https://www.tranktechnologies.com/progressive-web-app-development-company"]')
        self.hybrid_mobile_app_development = page.locator('//a[@href="https://www.tranktechnologies.com/hybrid-mobile-app-development-company"]')
        self.apps_list = [self.app_development,self.ios_mobile_app_development, self.android_mobile_app_development, self.progressive_web_app_development, self.hybrid_mobile_app_development]

        # Graphic Design
        self.graphic_design = page.locator('//a[@href="https://www.tranktechnologies.com/graphic-design-company"]')
        self.logo_design = page.locator('//a[@href="https://www.tranktechnologies.com/logo-design-company"]')
        self.banner_design = page.locator('//a[@href="https://www.tranktechnologies.com/banner-design-company"]')
        self.packaging_design = page.locator('//a[@href="https://www.tranktechnologies.com/packaging-design-company"]')
        self.business_cards_design = page.locator('//a[@href="https://www.tranktechnologies.com/business-cards-design-company"]')
        self.graphic_design_list = [self.graphic_design,self.logo_design, self.banner_design, self.packaging_design, self.business_cards_design]

    def web_development_clicking(self):
        for i in self.web_options:
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def ui_development_clicking(self):
        for i in self.ui_ux_list:
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def app_development_clicking(self):
        for i in self.apps_list:
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def graph_development_clicking(self):
        for i in self.graphic_design_list:
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()