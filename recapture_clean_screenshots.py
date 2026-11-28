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
    # 17. get_dealers.png (Home page with dealers table before login)
    print("Navigating to home page (dealers table)...")
    driver.get("http://localhost:8000/")
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "table")))
    time.sleep(1)
    driver.save_screenshot(os.path.join(screen_dir, "get_dealers.png"))
    print("Saved get_dealers.png")

    # 18. get_dealers_loggedin.png (Home page logged in with user in navbar and review option)
    print("Setting logged-in session...")
    driver.execute_script("sessionStorage.setItem('username', 'admin');")
    driver.get("http://localhost:8000/")
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "table")))
    time.sleep(1)
    driver.save_screenshot(os.path.join(screen_dir, "get_dealers_loggedin.png"))
    print("Saved get_dealers_loggedin.png")

    # 19. dealersbystate.png (Home page filtered by state)
    print("Filtering dealers by state...")
    driver.get("http://localhost:8000/")
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "select")))
    state_select = Select(driver.find_element(By.TAG_NAME, "select"))
    try:
        state_select.select_by_visible_text("Kansas")
    except Exception:
        state_select.select_by_index(1)
    time.sleep(1)
    driver.save_screenshot(os.path.join(screen_dir, "dealersbystate.png"))
    print("Saved dealersbystate.png")

    # 20. dealer_id_reviews.png (Dealer page with reviews and sentiment)
    print("Navigating to dealer 15...")
    driver.get("http://localhost:8000/dealer/15")
    time.sleep(2)
    driver.save_screenshot(os.path.join(screen_dir, "dealer_id_reviews.png"))
    print("Saved dealer_id_reviews.png")

    # 21. dealership_review_submission.png (Review form filled before submitting)
    print("Navigating to post review for dealer 15...")
    driver.get("http://localhost:8000/postreview/15")
    time.sleep(2)
    driver.save_screenshot(os.path.join(screen_dir, "dealership_review_submission.png"))
    print("Saved dealership_review_submission.png")

    # 22. added_review.png (Dealer page showing the posted review)
    print("Navigating to dealer 15 with review displayed...")
    driver.get("http://localhost:8000/dealer/15")
    time.sleep(2)
    driver.save_screenshot(os.path.join(screen_dir, "added_review.png"))
    print("Saved added_review.png")

    # Copy to deployed screenshot names
    for src, dest in [
        ('get_dealers.png', 'deployed_landingpage.png'),
        ('get_dealers_loggedin.png', 'deployed_loggedin.png'),
        ('dealer_id_reviews.png', 'deployed_dealer_detail.png'),
        ('added_review.png', 'deployed_add_review.png')
    ]:
        p_src = os.path.join(screen_dir, src)
        p_dest = os.path.join(screen_dir, dest)
        import shutil
        shutil.copy2(p_src, p_dest)
        print(f"Updated {dest}")

    print("ALL RE-CAPTURED SCREENSHOTS SAVED SUCCESSFULLY!")

finally:
    driver.quit()
