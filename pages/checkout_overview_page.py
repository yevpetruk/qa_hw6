from selenium.webdriver.common.by import By


class CheckoutOverviewPage:
    TOTAL_PRICE = (By.CLASS_NAME, "summary_total_label")

    def __init__(self, driver):
        self.driver = driver

    def get_total_price(self):
        text = self.driver.find_element(*self.TOTAL_PRICE).text
        # "Total: $58.29" → 58.29
        return float(text.replace("Total: $", ""))
