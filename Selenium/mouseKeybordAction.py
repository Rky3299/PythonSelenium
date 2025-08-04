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
driver.get("https://magento.softwaretestingboard.com/")
driver.implicitly_wait(3)
driver.maximize_window()



# ActionHandles

woman = driver.find_element(By.XPATH,"//a[@id='ui-id-4']")

action = ActionChains(driver)

action.move_to_element(woman).perform()

tops = driver.find_element(By.XPATH, "//a[@id='ui-id-9']")

action.move_to_element(tops).perform()

jakets = driver.find_element(By.XPATH, "//a[@id='ui-id-11']")

action.move_to_element(jakets).perform()

action.click(jakets).perform()


time.sleep(4)

search = driver.find_element(By.ID, "search")

action.click(search).key_down(Keys.SHIFT).send_keys('Test').key_up(Keys.SHIFT).send_keys(Keys.ENTER).perform()
# 1. Move to elements
# 2. Keys Actions

#automationtesting #software #job #tutorial #interview #pycharm