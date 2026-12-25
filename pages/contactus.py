
class contact:
    def __init__(self, page):
        self.page = page
        self.contact = page.locator('(//a[@href="https://www.tranktechnologies.com/contact-us"])[1]')
        self.name = page.locator('(//input[@placeholder="Your Name"])[2]')
        self.email = page.locator('(//input[@type="email"])[2]')
        self.otp = page.locator('(//input[@type="text"])[6]')
        self.company = page.locator('(//input[@name="company"])[2]')
        self.service = page.locator('(//select[@name="service"])[2]')
        self.phone =page.locator('(//input[@placeholder="Your Phone"])[2]')
        self.message = page.locator('(//textarea[@placeholder="Message"])[2]')
        self.contact_list = [self.contact, self.name, self.email, self.otp, self.company, self.service, self.phone, self.message]

    def contact_form_filling(self):
        self.contact.click()
        self.page.wait_for_load_state("load")
        self.name.fill("Sneha")
        self.email.fill("sneha@gmail.com")
        self.otp.fill("1234")
        self.company.fill("ABC")
        self.service.select_option(label="App Development")
        self.phone.fill("9890896342")
        self.message.fill("Automation Testing Practice")
        self.page.wait_for_timeout(5000)
        self.page.go_back()
