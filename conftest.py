import pytest
import time

@pytest.fixture
def activate(page):
    page.goto("https://studentlecturerdashboard.netlify.app/")
    yield page

   # page.delete_account = page.locator(".btn-danger-outline").click()
   # page.confirm_delete = page.locator("//*[@id='root']/div/div[1]/div/div/button[2]").click()
    time.sleep(2)
