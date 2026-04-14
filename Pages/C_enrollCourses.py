class EnrollCoursesPage:
    def __init__(self, page):
        self.page = page

    def click_enroll_qa_course(self):
        self.enroll_qa_course = self.page.locator("//*[@id='tabpanel-enroll']/div/ul/li[1]/button").click()
    
    def click_enroll_database_course(self):
        self.enroll_database_course = self.page.locator("//*[@id='tabpanel-enroll']/div/ul/li[2]/button").click()

    def click_enroll_selenium_course(self):
        self.enroll_selenium_course = self.page.locator("//*[@id='tabpanel-enroll']/div/ul/li[3]/button").click()

    def click_enroll_math_course(self):
        self.enroll_math_course = self.page.locator("//*[@id='tabpanel-enroll']/div/ul/li[4]/button").click()

    def click_enroll_history_course(self):
        self.enroll_history_course = self.page.locator("//*[@id='tabpanel-enroll']/div/ul/li[5]/button").click()

    def click_enroll_physics_course(self):
        self.enroll_physics_course = self.page.locator("//*[@id='tabpanel-enroll']/div/ul/li[6]/button").click()

    def click_enroll_web_dev_course(self):
        self.enroll_web_dev_course = self.page.locator("//*[@id='tabpanel-enroll']/div/ul/li[7]/button").click()