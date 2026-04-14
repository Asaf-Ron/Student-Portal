class HomePage:
    def __init__(self, page):
        self.page = page

    def click_enroll_tab(self):
        self.enroll_tab = self.page.locator("#tab-enroll").click()
    
    def click_appeal_tab(self):
        self.appeal_tab = self.page.locator("#tab-appeals").click()
    
    def click_notifications_tab(self):
        self.notifications_tab = self.page.locator("#tab-notifications").click()

    def click_account_tab(self):
        self.account_tab = self.page.locator("#tab-account").click()
    
    def click_courses_tab(self):
        self.courses_tab = self.page.locator("#tab-courses").click()
        