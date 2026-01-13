from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.checkout_overview_page import CheckoutOverviewPage


def test_checkout_total_price(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)
    checkout_page = CheckoutPage(driver)
    overview_page = CheckoutOverviewPage(driver)

    # Login
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    # Add products
    inventory_page.add_products_to_cart()
    inventory_page.go_to_cart()

    # Checkout
    cart_page.checkout()

    # Fill form
    checkout_page.fill_form("Ivan", "Ivanov", "12345")

    # Check total price
    total_price = overview_page.get_total_price()
    assert total_price == 58.29, f"Ожидалось 58.29, но получили {total_price}"
