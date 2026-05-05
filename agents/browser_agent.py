import os
import random
import time
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright

load_dotenv()

class NaukriBrowserAgent:
    def __init__(self):
        self.email = os.getenv("NAUKRI_EMAIL")
        self.password = os.getenv("NAUKRI_PASSWORD")
        self.browser_context = None
        self.page = None

    def human_delay(self, min_sec=1, max_sec=3):
        time.sleep(random.uniform(min_sec, max_sec))

    def start(self):
        playwright = sync_playwright().start()
        
        # Use launch_persistent_context to keep your login session alive
        # Change 'user_data' to any folder name you like; it stores your cookies/cache
        user_data_dir = "./napplya_user_data"
        
        self.browser_context = playwright.chromium.launch_persistent_context(
            user_data_dir,
            headless=False,
            args=["--start-maximized"]
        )
        self.page = self.browser_context.new_page()

    def check_and_login(self):
        print("Checking session status...")
        self.page.goto("https://www.naukri.com/")
        self.human_delay(2, 4)

        # Check if 'Login' button exists (implies we are NOT logged in)
        login_button = self.page.query_selector("text=Login")
        
        if login_button:
            print("Login required. Attempting to sign in...")
            login_button.click()
            self.human_delay()
            
            # Use credentials only if specifically asked
            if self.email and self.password:
                self.page.fill("input[placeholder*='Enter your active Email']", self.email)
                self.page.fill("input[placeholder*='Enter your password']", self.password)
                self.human_delay()
                self.page.click("button[type='submit']")
                print("Credentials submitted.")
                self.human_delay(5, 7)
            else:
                print("⚠️ Login needed but no credentials found in .env!")
        else:
            print("✅ Already logged in or session resumed.")

    def search_jobs(self, keyword="Agentic AI", location="Hyderabad"):
        print(f"Searching for {keyword} in {location}...")
        # Navigate directly to search if search bar isn't visible on home
        self.page.wait_for_selector("input[placeholder*='skills']", timeout=10000)
        
        self.page.fill("input[placeholder*='skills']", keyword)
        self.human_delay()
        self.page.fill("input[placeholder*='location']", location)
        self.human_delay()
        
        self.page.keyboard.press("Enter")
        self.human_delay(4, 6)
        print("Search results loaded.")

    def close(self):
        self.browser_context.close()

if __name__ == "__main__":
    agent = NaukriBrowserAgent()
    agent.start()
    agent.check_and_login()
    agent.search_jobs()
    # Keeping browser open for a bit so you can see results
    time.sleep(10) 
    agent.close()