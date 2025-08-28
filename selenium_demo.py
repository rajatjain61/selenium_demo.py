from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

def selenium_demo():
    # Setup WebDriver (make sure chromedriver is installed and in your PATH)
    driver = webdriver.Chrome()
    try:
        # Open Google
        driver.get("https://www.google.com")

        # Find the search box
        search_box = driver.find_element(By.NAME, "q")

        # Enter search text and press Enter
        search_box.send_keys("Selenium automation")
        search_box.send_keys(Keys.RETURN)

        # Wait for results to load
        time.sleep(3)

        # Print the title of the page
        print(driver.title)

    finally:
        # Close the browser
        driver.quit()

if __name__ == "__main__":
    selenium_demo()
