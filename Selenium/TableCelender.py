from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

import time
 

chr_Options = Options()
chr_Options.add_experimental_option("detach", True)
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chr_Options)
driver.get("https://www.redbus.in/")
driver.implicitly_wait(3)
driver.maximize_window()

select_date = "20-Feb-2025"

dates = select_date.split("-")

driver.find_element(By.ID, "onward_cal").click()

