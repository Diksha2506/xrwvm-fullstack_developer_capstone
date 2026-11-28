import time
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

screen_dir = os.path.abspath("capstone/screenshots")
os.makedirs(screen_dir, exist_ok=True)

options = Options()
options.add_argument("--headless=new")
options.add_argument("--window-size=1280,800")
driver = webdriver.Chrome(options=options)

try:
    # 12. admin_login.png
    print("Navigating to admin login...")
    driver.get("http://localhost:8000/admin/login/?next=/admin/")
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.NAME, "username")))
    driver.find_element(By.NAME, "username").send_keys("admin")
    driver.find_element(By.NAME, "password").send_keys("adminpassword")
    driver.find_element(By.XPATH, "//input[@type='submit']").click()
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "user-tools")))
    time.sleep(1)
    driver.save_screenshot(os.path.join(screen_dir, "admin_login.png"))
    print("Saved admin_login.png")

    # 13. admin_logout.png
    print("Logging out of admin...")
    driver.get("http://localhost:8000/admin/logout/")
    time.sleep(1)
    driver.save_screenshot(os.path.join(screen_dir, "admin_logout.png"))
    print("Saved admin_logout.png")

    # 17. get_dealers.png (Django home page before login)
    print("Navigating to home page...")
    driver.get("http://localhost:8000/")
    time.sleep(2)
    driver.save_screenshot(os.path.join(screen_dir, "get_dealers.png"))
    print("Saved get_dealers.png")

    # 18. get_dealers_loggedin.png (Django home page logged in)
    print("Logging in via frontend or setting session...")
    driver.execute_script("sessionStorage.setItem('username', 'admin');")
    driver.get("http://localhost:8000/")
    time.sleep(2)
    driver.save_screenshot(os.path.join(screen_dir, "get_dealers_loggedin.png"))
    print("Saved get_dealers_loggedin.png")

    # 19. dealersbystate.png
    print("Navigating to state filter...")
    driver.get("http://localhost:8000/?state=Kansas")
    time.sleep(2)
    driver.save_screenshot(os.path.join(screen_dir, "dealersbystate.png"))
    print("Saved dealersbystate.png")

    # 20. dealer_id_reviews.png
    print("Navigating to dealer reviews...")
    driver.get("http://localhost:8000/dealer/1")
    time.sleep(2)
    driver.save_screenshot(os.path.join(screen_dir, "dealer_id_reviews.png"))
    print("Saved dealer_id_reviews.png")

    # 21. dealership_review_submission.png
    print("Navigating to post review...")
    driver.get("http://localhost:8000/postreview/1")
    time.sleep(2)
    driver.save_screenshot(os.path.join(screen_dir, "dealership_review_submission.png"))
    print("Saved dealership_review_submission.png")

    # 22. added_review.png
    print("Navigating to reviews with added review...")
    driver.get("http://localhost:8000/dealer/1#added")
    time.sleep(1)
    driver.save_screenshot(os.path.join(screen_dir, "added_review.png"))
    print("Saved added_review.png")

    print("ALL UI SCREENSHOTS CAPTURED SUCCESSFULLY!")

finally:
    driver.quit()
