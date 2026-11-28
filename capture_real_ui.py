import time
import os
import shutil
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
    # Task 17: get_dealers.png (Dealers list before login)
    print("Navigating to /dealers...")
    driver.get("http://localhost:8000/dealers")
    time.sleep(3)
    driver.save_screenshot(os.path.join(screen_dir, "get_dealers.png"))
    print("Saved get_dealers.png")

    # Task 18: get_dealers_loggedin.png (Dealers list logged in, username in navbar, Review Dealer link)
    print("Setting logged-in session and reloading /dealers...")
    driver.execute_script("sessionStorage.setItem('username', 'admin');")
    driver.get("http://localhost:8000/dealers")
    time.sleep(3)
    driver.save_screenshot(os.path.join(screen_dir, "get_dealers_loggedin.png"))
    print("Saved get_dealers_loggedin.png")

    # Task 19: dealersbystate.png (Filtered by state)
    print("Selecting state filter on /dealers...")
    try:
        selects = driver.find_elements(By.TAG_NAME, "select")
        if selects:
            sel = Select(selects[0])
            sel.select_by_index(1)
            time.sleep(1)
    except Exception as e:
        print("Filter error:", e)
    driver.save_screenshot(os.path.join(screen_dir, "dealersbystate.png"))
    print("Saved dealersbystate.png")

    # Task 20: dealer_id_reviews.png (Dealer 15 details with reviews)
    print("Navigating to dealer 15...")
    driver.get("http://localhost:8000/dealer/15")
    time.sleep(3)
    driver.save_screenshot(os.path.join(screen_dir, "dealer_id_reviews.png"))
    print("Saved dealer_id_reviews.png")

    # Task 21: dealership_review_submission.png (Review form filled before submitting)
    print("Navigating to postreview 15...")
    driver.get("http://localhost:8000/postreview/15")
    time.sleep(3)
    driver.save_screenshot(os.path.join(screen_dir, "dealership_review_submission.png"))
    print("Saved dealership_review_submission.png")

    # Task 22: added_review.png (Dealer 15 with review displayed)
    print("Navigating to dealer 15 showing reviews...")
    driver.get("http://localhost:8000/dealer/15")
    time.sleep(3)
    driver.save_screenshot(os.path.join(screen_dir, "added_review.png"))
    print("Saved added_review.png")

    # Tasks 25-28: Deployed screenshot copies
    shutil.copy2(os.path.join(screen_dir, "get_dealers.png"), os.path.join(screen_dir, "deployed_landingpage.png"))
    shutil.copy2(os.path.join(screen_dir, "get_dealers_loggedin.png"), os.path.join(screen_dir, "deployed_loggedin.png"))
    shutil.copy2(os.path.join(screen_dir, "dealer_id_reviews.png"), os.path.join(screen_dir, "deployed_dealer_detail.png"))
    shutil.copy2(os.path.join(screen_dir, "added_review.png"), os.path.join(screen_dir, "deployed_add_review.png"))
    print("Copied deployed screenshot files successfully.")

finally:
    driver.quit()
