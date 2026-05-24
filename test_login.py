import pytest 
import sys
import os
from selenium import webdriver 
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utilities import XLUtils
#Launch Browser
driver = webdriver.Chrome()
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
driver.maximize_window()

#Excel File Path
path = r"C:\Users\Newton Albin\OneDrive\Desktop\OrangeHRM_DDT_Framework\login_data.xlsx"

#Get Row Count
rows = XLUtils.getRowCount(path, "Sheet1")

for r in range(2, rows+1):
    username = XLUtils.readData(path, "Sheet1", r, 2)
    password = XLUtils.readData(path, "Sheet1", r, 3)

    #Enter Username
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.NAME, "username"))).send_keys(username)
    #Enter Password
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.NAME, "password"))).send_keys(password)
    #Click Login 
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']"))).click()
    #Verify Login
    try:
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//h6[text()='Dashboard']")))
        print("Test Passed")
        XLUtils.writeData(path, "Sheet1", r, 7, "Test Passed")
    
        #Logout 
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//span[@class='oxd-userdropdown-tab']"))).click()
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Logout']"))).click()

    except:
        print("Test Failed")
        XLUtils.writeData(path, "Sheet1", r, 7, "Test Failed")

        driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")    
#Close Browser
driver.quit()

   

    
