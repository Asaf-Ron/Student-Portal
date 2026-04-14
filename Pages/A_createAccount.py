class CreateAccountPage:
    def __init__(self, page):
        self.page = page
    
    def create_account(self, fullname, email, password):
        self.page.locator(".btn-link").click()
        self.fullname = self.page.locator("//*[@id='root']/div/div/form/input[1]").fill(fullname)
        self.email = self.page.locator("//*[@id='root']/div/div/form/input[2]").fill(email)
        self.password = self.page.locator("//*[@id='root']/div/div/form/input[3]").fill(password)
        self.register_button = self.page.locator(".btn-primary").click()