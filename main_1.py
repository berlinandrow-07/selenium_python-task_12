import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

@pytest.fixture
def setup():
    # setup code
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://www.guvi.in/")
    yield driver
    # teardown code
    driver.quit()

# find child,parent,following sibling,parent element of href
def test_relative_path(setup):
    driver=setup
    #live_classes
    live_classes_child=driver.find_element(By.XPATH,"(//p[text()='LIVE Classes'])[1]")
    assert live_classes_child.text =="LIVE Classes"

    live_classes_parent=driver.find_element(By.XPATH,"(//p[text()='LIVE Classes'])[1]/parent::div")
    assert live_classes_parent.get_attribute('id')=='solutions'

    live_classes_sibling =driver.find_element(By.XPATH,"(//p[contains(text(),'LIVE Classes')])[1]/following-sibling::*[local-name()='svg']")
    assert live_classes_sibling.get_attribute('fill') == 'none'

    live_classes_href=driver.find_element(By.XPATH,"//a[(@href='#liveClass')]/parent::div")
    assert live_classes_href.get_attribute('class')=='⭐️qrcgsc-0 scrollsection sticky top-0 lg:py-2'

    #Courses
    Courses_child= driver.find_element(By.XPATH, "(//p[text()='Courses'])[1]")
    assert Courses_child.text == "Courses"

    Courses_parent=driver.find_element(By.XPATH,"(//p[text()='Courses'])[1]/parent::div")
    assert Courses_parent.get_attribute('id')=='solutions'

    Courses_sibling =driver.find_element(By.XPATH,"(//p[contains(text(),'Courses')])[1]/following-sibling::*[local-name()='svg']")
    assert Courses_sibling.get_attribute('fill') == 'none'

    Courses_href=driver.find_element(By.XPATH,"//a[(@href='#courses')]/parent::div")
    assert Courses_href.get_attribute('class')=='⭐️qrcgsc-0 scrollsection sticky top-0 lg:py-2'

    #Practice
    Practice_child= driver.find_element(By.XPATH, "(//p[text()='Practice'])[1]")
    assert Practice_child.text == "Practice"

    Practice_parent=driver.find_element(By.XPATH,"(//p[text()='Practice'])[1]/parent::div")
    assert Practice_parent.get_attribute('id')=='solutions'

    Practice_sibling =driver.find_element(By.XPATH,"(//p[contains(text(),'Practice')])[1]/following-sibling::*[local-name()='svg']")
    assert Practice_sibling.get_attribute('fill') == 'none'

    Practice_href=driver.find_element(By.XPATH,"//a[(@href='#practicePlatform')]/parent::div")
    assert Practice_href.get_attribute('class')=='⭐️qrcgsc-0 scrollsection sticky top-0 lg:py-2'

    #Resources
    Resources_child= driver.find_element(By.XPATH, "(//p[text()='Resources'])[1]")
    assert Resources_child.text == "Resources"

    Resources_parent=driver.find_element(By.XPATH,"(//p[text()='Resources'])[1]/parent::div")
    assert Resources_parent.get_attribute('id')=='solutions'

    Resources_sibling =driver.find_element(By.XPATH,"(//p[contains(text(),'Resources')])[1]/following-sibling::*[local-name()='svg']")
    assert Resources_sibling.get_attribute('fill') == 'none'

    Resources_href=driver.find_element(By.XPATH,"//a[(@href='#leaderBoard')]/parent::div")
    assert Resources_href.get_attribute('class')=='⭐️qrcgsc-0 scrollsection sticky top-0 lg:py-2'

    #Products
    Products_child = driver.find_element(By.XPATH, "(//p[text()='Our Products'])[1]")
    assert Products_child.text == "Our Products"

    Products_parent = driver.find_element(By.XPATH, "(//p[text()='Our Products'])[1]/parent::div")
    assert Products_parent.get_attribute('id') == 'solutions'

    Products_sibling = (driver.find_element(By.XPATH ,"(//p[contains(text(),'Our Products')])[1]/following-sibling::*[local-name()='svg']"))
    assert Products_sibling.get_attribute('fill') == 'none'

    Products_href = driver.find_element(By.XPATH, "(//a[contains(@href,'study')])[1]/parent::li")
    assert Products_href.get_attribute('class') == '⭐️xkcuy0-0'

   #Login
    Login_child = driver.find_element(By.XPATH, "(//button[@id='login-btn'])[1]")
    assert  Login_child.text == "Login"

    Login_parent = driver.find_element(By.XPATH, "(//button[@id='login-btn'])[1]/parent::div")
    assert Login_parent.get_attribute('class') == '⭐️3hk5qd-0 flex gap-5 z-50'

    Login_sibling = (driver.find_element(By.XPATH ,"(//button[@id='login-btn'])[1]/following-sibling::button"))
    assert  Login_sibling.text == 'Sign up'

    Login_href = driver.find_element(By.XPATH, "//a[contains(@href,'https://forum.guvi.in/session/sso')]/parent::div")
    assert  Login_href.get_attribute('class') == '⭐️xx4i6m-2 collapse-content flex flex-col items-center gap-2'

# find all ancestors,all following sibling and all preceding element
def test_axes(setup):
    driver = setup

    #live_classes
    live_classes_ancestors=driver.find_elements(By.XPATH,"(//p[text()='LIVE Classes'])[1]/ancestor::div")
    for a in live_classes_ancestors:
       print(a.get_attribute('class'))
    assert len(live_classes_ancestors)>0

    live_classes_siblings=driver.find_elements(By.XPATH,"(//p[text()='LIVE Classes'])[1]/following-sibling::*")
    for a in live_classes_siblings:
       print(a.get_attribute('class'))
    assert len(live_classes_siblings)>0

    live_classes_preceding= driver.find_elements(By.XPATH, "(//p[text()='LIVE Classes'])[1]/preceding::div ")
    for a in live_classes_preceding:
        print(a.get_attribute('class'))
    assert len(live_classes_preceding) > 0

    #Courses
    Courses_ancestors = driver.find_elements(By.XPATH, "(//p[text()='Courses'])[1]/ancestor::div")
    for a in Courses_ancestors:
        print(a.get_attribute('class'))
    assert len(Courses_ancestors) > 0

    Courses_siblings = driver.find_elements(By.XPATH, "(//p[text()='Courses'])[1]/following-sibling::*")
    for a in Courses_siblings:
        print(a.get_attribute('class'))
    assert len(Courses_siblings) > 0

    Courses_preceding = driver.find_elements(By.XPATH, "(//p[text()='Courses'])[1]/preceding::div ")
    for a in Courses_preceding:
        print(a.get_attribute('class'))
    assert len(Courses_preceding) > 0

    #Practice
    Practice_ancestors = driver.find_elements(By.XPATH, "(//p[text()='Practice'])[1]/ancestor::div")
    for a in Practice_ancestors:
        print(a.get_attribute('class'))
    assert len(Practice_ancestors) > 0

    Practice_siblings = driver.find_elements(By.XPATH, "(//p[text()='Practice'])[1]/following-sibling::*")
    for a in Practice_siblings:
        print(a.get_attribute('class'))
    assert len(Practice_siblings) > 0

    Practice_preceding = driver.find_elements(By.XPATH, "(//p[text()='Practice'])[1]/preceding::div ")
    for a in Practice_preceding:
        print(a.get_attribute('class'))
    assert len(Practice_preceding) > 0

    #Resources
    Resources_ancestors = driver.find_elements(By.XPATH, "(//p[text()='Resources'])[1]/ancestor::div")
    for a in Resources_ancestors:
        print(a.get_attribute('class'))
    assert len(Resources_ancestors) > 0

    Resources_siblings = driver.find_elements(By.XPATH, "(//p[text()='Resources'])[1]/following-sibling::*")
    for a in Resources_siblings:
        print(a.get_attribute('class'))
    assert len(Resources_siblings) > 0

    Resources_preceding = driver.find_elements(By.XPATH, "(//p[text()='Resources'])[1]/preceding::div ")
    for a in Resources_preceding:
        print(a.get_attribute('class'))
    assert len(Resources_preceding) > 0

    #Products
    Products_ancestors = driver.find_elements(By.XPATH, "(//p[text()='Our Products'])[1]/ancestor::div")
    for a in Products_ancestors:
        print(a.get_attribute('class'))
    assert len(Products_ancestors) > 0

    Products_siblings = driver.find_elements(By.XPATH, "(//p[text()='Our Products'])[1]/following-sibling::*")
    for a in Products_siblings:
        print(a.get_attribute('class'))
    assert len(Products_siblings) > 0

    Products_preceding = driver.find_elements(By.XPATH, "(//p[text()='Our Products'])[1]/preceding::div ")
    for a in Products_preceding:
        print(a.get_attribute('class'))
    assert len(Products_preceding) > 0

    #Login
    Login_ancestors = driver.find_elements(By.XPATH, "(//button[@id='login-btn'])[1]/ancestor::div")
    for a in Login_ancestors:
        print(a.get_attribute('class'))
    assert len(Login_ancestors) > 0

    Login_siblings = driver.find_elements(By.XPATH, "(//button[@id='login-btn'])[1]/following-sibling::*")
    for a in Login_siblings:
        print(a.get_attribute('class'))
    assert len(Login_siblings) > 0

    Login_preceding = driver.find_elements(By.XPATH, "(//button[@id='login-btn'])[1]/preceding::div ")
    for a in Login_preceding:
        print(a.get_attribute('class'))
    assert len(Login_preceding) > 0

    #sign up(no following sibling)
    Sign_up_ancestors = driver.find_elements(By.XPATH, "(//button[text()='Sign up'])[1]/ancestor::div")
    for a in Sign_up_ancestors:
        print(a.get_attribute('class'))
    assert len(Sign_up_ancestors) > 0

    Sign_up_preceding = driver.find_elements(By.XPATH, "(//button[text()='Sign up'])[1]/preceding::div ")
    for a in Sign_up_preceding:
        print(a.get_attribute('class'))
    assert len(Sign_up_preceding) > 0

#pytest main_1.py --html=report.html --self-contained-html



