Selenium Automation Demo
This repository contains a simple Selenium automation script that demonstrates how to perform a Google search using Python and Selenium WebDriver.

Script Overview
The script launches a Chrome browser, navigates to Google.com, searches for the term "Selenium automation", waits for the search results page to load, prints the page title to the console, and then closes the browser.

Prerequisites
Python 3.x installed. Download it from python.org.

Google Chrome browser installed.

ChromeDriver corresponding to your Chrome version installed and added to your system PATH. Download ChromeDriver from https://sites.google.com/chromium.org/driver/.

Selenium Python package installed. Install it using pip:

bash
pip install selenium
How to Use
Clone or download this repository.

Open a terminal or command prompt and navigate to the folder containing selenium_demo.py.

Run the script with:

bash
python selenium_demo.py
Watch as the browser opens, performs a Google search, then closes.

The title of the search results page will be printed in the terminal.

Notes
If you want to use a different browser (e.g., Firefox), download the appropriate WebDriver and update the script accordingly.

The script uses a fixed time.sleep(3) to wait for the page to load; adjust this as needed or implement Selenium waits for more robustness.

Make sure your system PATH includes the directory where ChromeDriver is located to avoid WebDriver errors.

License
This project is licensed under the MIT License.
