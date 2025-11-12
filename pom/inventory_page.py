from playwright.sync_api import Page, Locator

class InventoryPage:
    def __init__(self, page: Page):
        self.page = page

        self.shopping_cart_button: Locator = page.locator("[data-test=\"shopping-cart-link\"]")
        self.cart_header: Locator = page.locator("[data-test=\"title\"]")
        self.shopping_cart_badge: Locator = page.locator("[data-test=\"shopping-cart-badge\"]")

        self.ADD_TO_CART_TEMPLATE = "[data-test=\"add-to-cart-{item_id}\"]"


    def add_product_to_cart(self, item_id: str):
        selector = self.ADD_TO_CART_TEMPLATE.format(item_id=item_id)
        self.page.locator(selector).click()

    def go_to_shopping_cart(self):
        self.shopping_cart_button.click()

    def shopping_cart_is_visible(self):
        if self.cart_header.is_visible():
            return True

