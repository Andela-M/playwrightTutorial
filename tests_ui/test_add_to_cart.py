
from playwright.sync_api import Page, expect
from pom.inventory_page import InventoryPage

def test_add_two_items_to_cart_and_verify(logged_in_page: Page):
    page = logged_in_page

    inventory_page = InventoryPage(page)
    saucelabs_backpack = 'sauce-labs-backpack'
    saucelabs_bolt_tshirt = 'sauce-labs-bolt-t-shirt'

    inventory_page.add_product_to_cart(saucelabs_backpack)
    inventory_page.add_product_to_cart(saucelabs_bolt_tshirt)
    inventory_page.go_to_shopping_cart()
    expect(inventory_page.shopping_cart_badge).to_have_text("2")

