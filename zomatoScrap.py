from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time

options = Options()
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument("start-maximized")
options.add_argument("user-agent=Mozilla/5.0")

driver = webdriver.Chrome(options=options)
driver.get("https://www.zomato.com/chennai")

wait = WebDriverWait(driver, 15)

# ✅ Wait until 1st restaurant loads
wait.until(EC.presence_of_element_located((By.XPATH, "//h4")))

# ✅ Scroll and load content properly
previous_height = 0
for _ in range(25):
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(3)
    current_height = driver.execute_script("return document.body.scrollHeight")
    if current_height == previous_height:
        break
    previous_height = current_height

# ✅ Extract Data
names = [el.text for el in driver.find_elements(By.XPATH, "//h4")]
cuisines = [el.text for el in driver.find_elements(By.XPATH, "//p[contains(@class,'sc')]")[::3]]
locations = [el.text for el in driver.find_elements(By.XPATH, "//p[contains(@class,'sc')]")[1::3]]
prices = [el.text for el in driver.find_elements(By.XPATH, "//*[contains(text(),'₹')]")]

# ✅ Remove mismatched lengths
min_len = min(len(names), len(cuisines), len(locations), len(prices))

df = pd.DataFrame({
    "Name": names[:min_len],
    "Cuisine": cuisines[:min_len],
    "Location": locations[:min_len],
    "Price for Two": prices[:min_len]
})

df.to_excel("Zomato_data.xlsx", index=False)
print("✅ Scraping Successful — Saved to Zomato_data.xlsx!")

driver.quit()
