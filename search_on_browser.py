#  open broeser and search for todays weather 
from selenium import webdriver 
from selenium.webdriver.common.keys import Keys
# import time    # to import time for automaticlly close the browser  
options=webdriver.ChromeOptions()

options.add_experimental_option("detach",True)
# setting path 
driver = webdriver.Chrome(options=options)

#  opening google 
driver.get("https://www.google.com")

# to make search on google
search_box = driver.find_element("name","q")
search_box.send_keys("Today's weather")
search_box.submit()

# waiting time            
# time.sleep(20)     }       {timer to close the browser}

# press enter to close the browser 
input("press enter to close the browser :")

# closing browser 
driver.quit()

