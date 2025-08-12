import time
import csv
from openpyxl import load_workbook
from datetime import datetime, timedelta
from xml.sax.handler import property_interning_dict

from pygments.lexer import default
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
# driver.get("https://www.selenium.dev/")
# logo_txt = "Getting Started"
# driver.maximize_window()
# driver.implicitly_wait(2)
# txt = driver.find_element(By.XPATH, "//h2").text
# assert logo_txt in txt
#
# driver.switch_to.new_window()
# driver.get("https://www.amazon.in/")
# select = Select(driver.find_element(By.ID, "searchDropdownBox"))
# select.select_by_value("search-alias=fashion")
# tabs = driver.window_handles
# print(tabs)
#
#
# for option in select.options:
#     print(f"{option}")
#
# first = tabs[0]
# driver.switch_to.window(first)
# options = get_default
# current_mon = datetime.now().month
# print(current_mon)
# next_mon = (current_mon%12)+1
# print(next_mon)

# driver.get(r"https://demo.automationtesting.in/Datepicker.html")
# driver.maximize_window()
# actions = ActionChains(driver)
# hoverele = driver.find_element(By.XPATH, '//a[text()="More"]')
# actions.move_to_element(hoverele).perform()
# time.sleep(1)
# driver.find_element(By.CSS_SELECTOR, 'a[href="Charts.html"]').click()
# time.sleep(4)

# driver.get(r"https://the-internet.herokuapp.com/horizontal_slider")
# driver.maximize_window()
# ele = driver.find_element(By.XPATH,"//input[@type='range']")
# actions = ActionChains(driver)
# actions.click_and_hold(ele).move_by_offset(30, 0).release().perform()
# time.sleep(10)

# driver.get(r"https://demo.automationtesting.in/Resizable.html")
# driver.maximize_window()
# moving_ele = driver.find_element(By.CSS_SELECTOR, '.ui-resizable-handle.ui-resizable-se.ui-icon.ui-icon-gripsmall-diagonal-se')
# ini_size = moving_ele.size
#
# actions = ActionChains(driver)
# actions.click_and_hold(moving_ele).move_by_offset(50, 50).release().perform()
# time.sleep(2)
# final_size = moving_ele.size
# print(ini_size, final_size)

csvfile = "csv"

list1 = []

with open("csvfile", 'r') as file:
    reader = csv.DictReader(file)
