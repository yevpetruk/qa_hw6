from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class InventoryPage:
    ADD_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
    ADD_TSHIRT = (By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")
    ADD_ONESIE = (By.ID, "add-to-cart-sauce-labs-onesie")
    CART = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def add_products_to_cart(self):
        self.driver.find_element(*self.ADD_BACKPACK).click()
        self.driver.find_element(*self.ADD_TSHIRT).click()
        self.driver.find_element(*self.ADD_ONESIE).click()

    def go_to_cart(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CART)
        ).click()
