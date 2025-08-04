from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

chr_options = Options()
chr_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chr_options)
driver.get("https://demo.automationtesting.in/Register.html")


# driver.find_element(By.XPATH,"//input[@value='FeMale']").click()
driver.find_element(By.XPATH,"//input[@value='Male']").click()

li = driver.find_elements(By.XPATH, "//input[@type='checkbox']")

for ele in li:
    val = ele.get_attribute('value')
    print(val)
    if val == "Movies":
        ele.click()
    if val == "Cricket":
        ele.click()
    if val == "Hockey":
        ele.click()



# Radio Button


# z
# Check Box
# Get Attribute
# find Element
# find Elements
