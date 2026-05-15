from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


class AdNabuTestStore:

    def __init__(self):

        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install())
        )

        self.driver.maximize_window()

        self.wait = WebDriverWait(self.driver, 10)

    #Opened the Amazon Website
    
    def open_website(self):

        self.driver.get("https://www.amazon.in/")
        
    #Searched for the Product

    def search_product(self, product_name):

        search_box = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH,
    "//input[@placeholder='Search Amazon.in']")
            )
        )

        search_box.clear()

        search_box.send_keys(product_name)

        search_box.send_keys(Keys.ENTER)

    #Searched product has been added to the cart
    
    def add_product_to_cart(self):

        add_to_cart_button = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//*[@name='submit.addToCart']")
                )
            )

        add_to_cart_button.click()

    #Opened the cart
    
    def open_cart(self):

        cart_link = self.wait.until(
            EC.element_to_be_clickable(
                (By.ID,
    "nav-cart-count")
            )
        )

        cart_link.click()

    #Verified the product in the cart
    def verify_product_in_cart(self, product_name):

        cart_item = self.wait.until(
            EC.visibility_of_element_located(
            (  By.XPATH,
    "//*[@class='a-truncate-cut']"
            )
        )
        )

        assert cart_item.is_displayed()

        print(f"{product_name} added successfully to cart.")
        
    #Closed the browser

    def close_browser(self):

        self.driver.quit()

    #Main Method

def test_add_product_to_cart():

    product_name = "ASUS Vivobook 16,Intel Core i7-13620H Processor"
    
    #Created the object of the class
    shop = AdNabuTestStore()

    #Called all the functions with the help of Object
    try:

        shop.open_website()

        shop.search_product(product_name)

        shop.add_product_to_cart()

        shop.open_cart()

        shop.verify_product_in_cart(product_name)

    finally:

        shop.close_browser()


if __name__ == "__main__":

    test_add_product_to_cart()