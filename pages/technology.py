class technology:
    def __init__(self, page):
        self.page = page
        self.tech=page.locator('(//li[@class="drop_down"]//a[text()="Technologies"])[1]')

    #ecommerce
        self.ecommerce=page.locator('//strong[text()="eCommerce Development"]')
        self.magento=page.locator('//a[@href="https://www.tranktechnologies.com/magento-development"]')
        self.codeigniter=page.locator('//a[@href="https://www.tranktechnologies.com/codeigniter-development"]')
        self.bigcomm=page.locator('//a[@href="https://www.tranktechnologies.com/big-commerce"]')
        self.cscart=page.locator('//a[@href="https://www.tranktechnologies.com/cs-cart-development"]')
        self.nop=page.locator('//a[@href="https://www.tranktechnologies.com/nopcommerce-design-and-development-company"]')
        self.laravel=page.locator('//a[@href="https://www.tranktechnologies.com/laravel-development"]')
        self.drupal=page.locator('//a[@href="https://www.tranktechnologies.com/drupal-development"]')
        self.joomla=page.locator('//a[@href="https://www.tranktechnologies.com/joomla-development"]')
        self.express=page.locator('//a[@href="https://www.tranktechnologies.com/express-js-development"]')
        self.opencart=page.locator('//a[@href="https://www.tranktechnologies.com/opencart-development"]')
        self.wordpress=page.locator('//a[@href="https://www.tranktechnologies.com/wordpress-development"]')
        self.shopify=page.locator('//a[@href="https://www.tranktechnologies.com/shopify-development"]')
        self.nodejs=page.locator('//a[@href="https://www.tranktechnologies.com/node-js-development"]')
        self.woocommerce=page.locator('//a[@href="https://www.tranktechnologies.com/woocommerce-development"]')        
        self.prestashop=page.locator('//a[@href="https://www.tranktechnologies.com/prestashop-development"]')
        self.wix=page.locator('//a[@href="https://www.tranktechnologies.com/wix-development"]')
        self.reactjs=page.locator('//a[@href="https://www.tranktechnologies.com/react-js-development"]')
        self.ecommerce_options=[self.magento, self.codeigniter, self.bigcomm, self.cscart, self.nop, self.laravel, self.drupal, self.joomla,  self.express,  self.opencart, self.wordpress, self.shopify, self.nodejs, self.woocommerce, self.prestashop, self.wix, self.reactjs]
        
        #mobile development
        self.mobileApp=page.locator('//strong[text()="Mobile App Development"]') 
        self.react=page.locator('a[href="https://www.tranktechnologies.com/react-native-mobile-app-development"]')
        self.xamarin=page.locator('a[href="https://www.tranktechnologies.com/xamarin-mobile-app-development"]')
        self.flutter=page.locator('a[href="https://www.tranktechnologies.com/flutter-mobile-app-development"]')
        self.swift=page.locator('a[href="https://www.tranktechnologies.com/swift-mobile-app-development"]')
        self.enterprise=page.locator('a[href="https://www.tranktechnologies.com/enterprise-mobile-app-development"]')
        self.kotlin=page.locator('a[href="https://www.tranktechnologies.com/kotlin-mobile-app-development"]')
        self.ionic=page.locator('a[href="https://www.tranktechnologies.com/ionic-mobile-app-development"]')
        self.appointment=page.locator('a[href="https://www.tranktechnologies.com/appointment-booking-development"]')
        self.mobileApp_options=[self.mobileApp, self.react, self.xamarin, self.flutter, self.swift,  self.enterprise, self.kotlin, self.ionic, self.appointment]

        #AI
        self.artificial=page.locator('//strong[text()="Artificial Intelligence"]')

    def ecommerce_options_clicking(self):
        for i in self.ecommerce_options:
            self.tech.hover()
            self.ecommerce.hover()
            i.first.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def mobileApp_options_clicking(self):
            for i in self.mobileApp_options:
                self.tech.hover()
                self.mobileApp.hover()
                i.first.click()
                self.page.wait_for_load_state("load")
                self.page.go_back()

    def ai_options_clicking(self):
                self.tech.hover()
                self.artificial.click()
                self.page.wait_for_load_state("load")
                self.page.go_back()
        