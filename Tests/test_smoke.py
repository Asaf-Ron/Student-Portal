from Pages.A_createAccount import CreateAccountPage
from Pages.B_home import HomePage
from Pages.C_enrollCourses import EnrollCoursesPage
import time

def test_smoke(activate):
    create_account_page = CreateAccountPage(activate)
    home_page = HomePage(activate)
    enroll_courses_page = EnrollCoursesPage(activate)

    create_account_page.create_account("Asaf Ron", "asaf.ron2@example.com", "password123")
    home_page.click_enroll_tab()
    home_page.click_appeal_tab()
    home_page.click_notifications_tab()
    home_page.click_account_tab()
    home_page.click_courses_tab()
    home_page.click_enroll_tab()
    enroll_courses_page.click_enroll_qa_course()
