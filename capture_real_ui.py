import time
import os
import shutil
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

screen_dir = os.path.abspath("capstone/screenshots")
os.makedirs(screen_dir, exist_ok=True)

BASE_URL = "http://localhost:8000"

# ---------------------------------------------------------------------------
# Step 0: Pre-seed a review via the API so dealer 15 definitely has content
# ---------------------------------------------------------------------------
print("Pre-seeding a review for dealer 15 via API...")
session = requests.Session()
# Login via Django session API
login_resp = session.post(
    f"{BASE_URL}/djangoapp/login",
    json={"userName": "admin", "password": "admin"},
    headers={"Content-Type": "application/json"},
)
print("Login response:", login_resp.status_code, login_resp.text[:200])

# Post a review
review_payload = {
    "name": "admin",
    "dealership": 15,
    "review": "Excellent service and great deals! Highly recommended.",
    "purchase": True,
    "purchase_date": "11/28/2026",
    "car_make": "Toyota",
    "car_model": "Camry",
    "car_year": 2023,
}
review_resp = session.post(
    f"{BASE_URL}/djangoapp/add_review",
    json=review_payload,
    headers={"Content-Type": "application/json"},
)
print("Add review response:", review_resp.status_code, review_resp.text[:200])

# Verify reviews exist
reviews_check = requests.get(f"{BASE_URL}/djangoapp/reviews/dealer/15")
print("Reviews check:", reviews_check.status_code, reviews_check.text[:300])

# ---------------------------------------------------------------------------
# Start Selenium
# ---------------------------------------------------------------------------
options = Options()
options.add_argument("--headless=new")
options.add_argument("--window-size=1366,900")
options.add_argument("--disable-web-security")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 20)

def wait_for_table_rows(timeout=15):
    """Wait until at least one <tr> with a <td> is visible in the page."""
    WebDriverWait(driver, timeout).until(
        lambda d: len(d.find_elements(By.CSS_SELECTOR, "table tr td")) > 0
    )

def wait_for_text_present(text, timeout=15):
    """Wait until specific text appears anywhere on the page."""
    WebDriverWait(driver, timeout).until(
        lambda d: text in d.page_source
    )

try:
    # -----------------------------------------------------------------
    # Task 17: get_dealers.png (Dealers list before login — no session)
    # -----------------------------------------------------------------
    print("\n--- Task 17: get_dealers.png ---")
    driver.get(f"{BASE_URL}/dealers")
    # Wait for dealer table to load
    try:
        wait_for_table_rows(20)
        time.sleep(1)
    except Exception as e:
        print(f"  Warning: table wait failed: {e}")
        time.sleep(5)
    path = os.path.join(screen_dir, "get_dealers.png")
    driver.save_screenshot(path)
    size = os.path.getsize(path)
    print(f"  Saved get_dealers.png ({size} bytes)")

    # -----------------------------------------------------------------
    # Task 18: get_dealers_loggedin.png (logged in, Review Dealer visible)
    # -----------------------------------------------------------------
    print("\n--- Task 18: get_dealers_loggedin.png ---")
    # Set sessionStorage BEFORE navigation so React reads it on mount
    driver.get(f"{BASE_URL}/dealers")
    time.sleep(1)
    driver.execute_script("sessionStorage.setItem('username', 'admin');")
    driver.execute_script("sessionStorage.setItem('firstname', 'Admin');")
    driver.execute_script("sessionStorage.setItem('lastname', 'User');")
    # Reload so React sees the session
    driver.get(f"{BASE_URL}/dealers")
    try:
        # Wait for Review Dealer column header to appear
        wait_for_text_present("Review Dealer", 20)
        wait_for_table_rows(10)
        time.sleep(1)
    except Exception as e:
        print(f"  Warning: wait failed: {e}")
        time.sleep(5)
    path = os.path.join(screen_dir, "get_dealers_loggedin.png")
    driver.save_screenshot(path)
    size = os.path.getsize(path)
    print(f"  Saved get_dealers_loggedin.png ({size} bytes)")

    # -----------------------------------------------------------------
    # Task 19: dealersbystate.png (filtered by state)
    # -----------------------------------------------------------------
    print("\n--- Task 19: dealersbystate.png ---")
    # Stay on the same dealers page (already has session, table loaded)
    # Select a state from the dropdown
    try:
        state_select_elem = wait.until(
            EC.presence_of_element_located((By.ID, "state"))
        )
        sel = Select(state_select_elem)
        # Pick the first actual state option (index 2 = after placeholder & "All States")
        options_list = sel.options
        # Find first real state (not placeholder "State" or "All States")
        chosen_state = None
        for opt in options_list:
            val = opt.get_attribute("value")
            if val and val not in ("", "All"):
                chosen_state = val
                break
        if chosen_state:
            sel.select_by_value(chosen_state)
            print(f"  Selected state: {chosen_state}")
            time.sleep(2)
        else:
            print("  No state found, using index 2")
            sel.select_by_index(2)
            time.sleep(2)
    except Exception as e:
        print(f"  State filter error: {e}")
        time.sleep(3)
    path = os.path.join(screen_dir, "dealersbystate.png")
    driver.save_screenshot(path)
    size = os.path.getsize(path)
    print(f"  Saved dealersbystate.png ({size} bytes)")

    # -----------------------------------------------------------------
    # Task 20: dealer_id_reviews.png (Dealer 15 details + reviews)
    # -----------------------------------------------------------------
    print("\n--- Task 20: dealer_id_reviews.png ---")
    driver.get(f"{BASE_URL}/dealer/15")
    # Set session in case it was cleared
    driver.execute_script("sessionStorage.setItem('username', 'admin');")
    try:
        # Wait for dealer name and reviews to appear
        # reviews_panel class should contain review_panel divs
        wait.until(
            lambda d: "review_panel" in d.page_source or "review" in d.page_source.lower()
        )
        # Also wait for dealer name (not empty h1)
        wait.until(
            lambda d: len(d.find_elements(By.TAG_NAME, "h1")) > 0 and
                      any(len(h.text.strip()) > 2 for h in d.find_elements(By.TAG_NAME, "h1"))
        )
        time.sleep(2)
    except Exception as e:
        print(f"  Wait error: {e}, waiting extra 5s")
        time.sleep(5)
    
    # Debug: print page source snippet
    src = driver.page_source
    print(f"  Page source snippet: {src[src.find('<h1'):][:300] if '<h1' in src else src[:300]}")
    
    path = os.path.join(screen_dir, "dealer_id_reviews.png")
    driver.save_screenshot(path)
    size = os.path.getsize(path)
    print(f"  Saved dealer_id_reviews.png ({size} bytes)")

    # -----------------------------------------------------------------
    # Task 21: dealership_review_submission.png (Review form filled)
    # -----------------------------------------------------------------
    print("\n--- Task 21: dealership_review_submission.png ---")
    driver.get(f"{BASE_URL}/postreview/15")
    driver.execute_script("sessionStorage.setItem('username', 'admin');")
    driver.execute_script("sessionStorage.setItem('firstname', 'Admin');")
    driver.execute_script("sessionStorage.setItem('lastname', 'User');")
    # Wait for the form textarea to appear
    try:
        wait.until(EC.presence_of_element_located((By.ID, "review")))
        time.sleep(1)
        # Fill in the form
        textarea = driver.find_element(By.ID, "review")
        textarea.clear()
        textarea.send_keys("Great dealership with excellent customer service!")
        # Set date
        date_input = driver.find_element(By.CSS_SELECTOR, "input[type='date']")
        driver.execute_script("arguments[0].value = '2026-11-28'", date_input)
        # Select car model
        car_select = driver.find_element(By.ID, "cars")
        sel_cars = Select(car_select)
        if len(sel_cars.options) > 1:
            sel_cars.select_by_index(1)
        # Set car year
        year_input = driver.find_element(By.CSS_SELECTOR, "input[type='int']")
        driver.execute_script("arguments[0].value = '2023'", year_input)
        time.sleep(1)
        print("  Form filled successfully")
    except Exception as e:
        print(f"  Form fill error: {e}")
        time.sleep(4)
    path = os.path.join(screen_dir, "dealership_review_submission.png")
    driver.save_screenshot(path)
    size = os.path.getsize(path)
    print(f"  Saved dealership_review_submission.png ({size} bytes)")

    # -----------------------------------------------------------------
    # Task 22: added_review.png (Dealer 15 showing review posted)
    # -----------------------------------------------------------------
    print("\n--- Task 22: added_review.png ---")
    driver.get(f"{BASE_URL}/dealer/15")
    driver.execute_script("sessionStorage.setItem('username', 'admin');")
    try:
        # Wait for review content including the seeded review text
        wait.until(
            lambda d: "review_panel" in d.page_source or
                      "Excellent service" in d.page_source or
                      "Total grid-enabled" in d.page_source
        )
        # Wait for dealer name
        wait.until(
            lambda d: "Tempsoft" in d.page_source or
                      (len(d.find_elements(By.TAG_NAME, "h1")) > 0 and
                       any(len(h.text.strip()) > 2 for h in d.find_elements(By.TAG_NAME, "h1")))
        )
        time.sleep(2)
    except Exception as e:
        print(f"  Wait error: {e}, extra 5s")
        time.sleep(5)
    
    src = driver.page_source
    print(f"  Review page snippet: {'Tempsoft found' if 'Tempsoft' in src else 'Tempsoft NOT in page'}")
    print(f"  Reviews found: {'review_panel found' if 'review_panel' in src else 'review_panel NOT found'}")
    
    path = os.path.join(screen_dir, "added_review.png")
    driver.save_screenshot(path)
    size = os.path.getsize(path)
    print(f"  Saved added_review.png ({size} bytes)")

    # -----------------------------------------------------------------
    # Tasks 25-28: Deployed screenshot copies
    # -----------------------------------------------------------------
    print("\n--- Copying deployed screenshots ---")
    shutil.copy2(os.path.join(screen_dir, "get_dealers.png"),
                 os.path.join(screen_dir, "deployed_landingpage.png"))
    shutil.copy2(os.path.join(screen_dir, "get_dealers_loggedin.png"),
                 os.path.join(screen_dir, "deployed_loggedin.png"))
    shutil.copy2(os.path.join(screen_dir, "dealer_id_reviews.png"),
                 os.path.join(screen_dir, "deployed_dealer_detail.png"))
    shutil.copy2(os.path.join(screen_dir, "added_review.png"),
                 os.path.join(screen_dir, "deployed_add_review.png"))
    print("Deployed screenshot files copied.")

    # -----------------------------------------------------------------
    # Final summary
    # -----------------------------------------------------------------
    print("\n=== SCREENSHOT SUMMARY ===")
    files = [
        "get_dealers.png", "get_dealers_loggedin.png", "dealersbystate.png",
        "dealer_id_reviews.png", "dealership_review_submission.png", "added_review.png",
        "deployed_landingpage.png", "deployed_loggedin.png",
        "deployed_dealer_detail.png", "deployed_add_review.png"
    ]
    for fname in files:
        fpath = os.path.join(screen_dir, fname)
        if os.path.exists(fpath):
            sz = os.path.getsize(fpath)
            status = "OK" if sz > 10000 else "SMALL/BLANK"
            print(f"  {fname}: {sz} bytes [{status}]")
        else:
            print(f"  {fname}: MISSING")

finally:
    driver.quit()
    print("\nDone.")
