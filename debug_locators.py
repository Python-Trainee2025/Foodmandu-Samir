"""
Simplified Automatic Locator Finder
This will automatically find all locators and save them to a file
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def find_locators():
    driver = webdriver.Chrome()
    driver.maximize_window()

    results = {
        'SEARCH_INPUT': None,
        'FIND_RESTAURANT_BUTTON': None,
        'NARAYAN_DAI_KO_MOMO': None,
        'CHICKEN_STEAM_MOMO': None,
        'ADD_TO_BAG': None,
        'CHICKEN_STEAM_MOMO_INCREMENT': None,
        'VIEW_BAG': None,
        'REMOVE_ITEM': None
    }

    summary_text = []

    try:
        print("\n" + "="*70)
        print("AUTOMATIC LOCATOR FINDER FOR FOODMANDU")
        print("="*70)

        # Step 1: Load page
        print("\n[1/8] Loading Foodmandu...")
        driver.get("https://www.foodmandu.com/")
        time.sleep(5)
        driver.save_screenshot("auto_step1_homepage.png")

        # Step 2: Find search input
        print("[2/8] Finding search input...")
        search_selectors = [
            "//input[contains(@placeholder, 'Search')]",
            "//input[contains(@placeholder, 'search')]",
            "//input[@type='text']",
            "//input[@type='search']",
            "(//input)[1]",
        ]

        for selector in search_selectors:
            try:
                elem = driver.find_element(By.XPATH, selector)
                if elem.is_displayed():
                    results['SEARCH_INPUT'] = selector
                    print(f"   ✓ Found: {selector}")

                    # Test it
                    elem.send_keys("Momo")
                    time.sleep(1)
                    break
            except:
                continue

        if not results['SEARCH_INPUT']:
            print("   ⚠ Not found - needs manual inspection")
            summary_text.append("⚠ SEARCH_INPUT: Not found - needs manual XPath")
        else:
            summary_text.append(f"✓ SEARCH_INPUT = (By.XPATH, '{results['SEARCH_INPUT']}')")

        # Step 3: Find button
        print("[3/8] Finding search/find button...")
        button_selectors = [
            "//button[contains(., 'Find')]",
            "//button[contains(., 'Search')]",
            "//button[@type='submit']",
            "//span[contains(., 'Find')]/parent::button",
            "(//button)[1]",
        ]

        for selector in button_selectors:
            try:
                elem = driver.find_element(By.XPATH, selector)
                if elem.is_displayed():
                    results['FIND_RESTAURANT_BUTTON'] = selector
                    print(f"   ✓ Found: {selector}")
                    elem.click()
                    time.sleep(3)
                    driver.save_screenshot("auto_step3_results.png")
                    break
            except:
                continue

        if not results['FIND_RESTAURANT_BUTTON']:
            print("   ⚠ Not found")
            summary_text.append("⚠ FIND_RESTAURANT_BUTTON: Not found - needs manual XPath")
        else:
            summary_text.append(f"✓ FIND_RESTAURANT_BUTTON = (By.XPATH, '{results['FIND_RESTAURANT_BUTTON']}')")

        # Step 4: Find restaurant
        print("[4/8] Finding Narayan Dai Ko Momo restaurant...")
        restaurant_selectors = [
            "//img[contains(@alt, 'Narayan')]",
            "//a[contains(., 'Narayan')]//img",
            "//a[contains(@href, 'narayan')]",
            "//img[contains(@src, 'narayan')]",
        ]

        for selector in restaurant_selectors:
            try:
                elem = driver.find_element(By.XPATH, selector)
                if elem.is_displayed():
                    results['NARAYAN_DAI_KO_MOMO'] = selector
                    print(f"   ✓ Found: {selector}")

                    # Click parent link if it's an image
                    if elem.tag_name == 'img':
                        parent_link = elem.find_element(By.XPATH, "./..")
                        parent_link.click()
                    else:
                        elem.click()

                    time.sleep(3)
                    driver.save_screenshot("auto_step4_menu.png")
                    break
            except:
                continue

        if not results['NARAYAN_DAI_KO_MOMO']:
            print("   ⚠ Not found")
            summary_text.append("⚠ NARAYAN_DAI_KO_MOMO: Not found - needs manual XPath")
        else:
            summary_text.append(f"✓ NARAYAN_DAI_KO_MOMO = (By.XPATH, '{results['NARAYAN_DAI_KO_MOMO']}')")

        # Step 5: Find menu item
        print("[5/8] Finding Chicken Steam Momo...")
        menu_selectors = [
            "//span[contains(., 'Chicken Steam Momo')]",
            "//a[contains(., 'Chicken Steam Momo')]",
            "//div[contains(., 'Chicken Steam Momo')]",
            "//*[contains(text(), 'Chicken Steam Momo')]",
        ]

        for selector in menu_selectors:
            try:
                elem = driver.find_element(By.XPATH, selector)
                if elem.is_displayed():
                    results['CHICKEN_STEAM_MOMO'] = selector
                    print(f"   ✓ Found: {selector}")
                    elem.click()
                    time.sleep(3)
                    driver.save_screenshot("auto_step5_modal.png")
                    break
            except:
                continue

        if not results['CHICKEN_STEAM_MOMO']:
            print("   ⚠ Not found")
            summary_text.append("⚠ CHICKEN_STEAM_MOMO: Not found - needs manual XPath")
        else:
            summary_text.append(f"✓ CHICKEN_STEAM_MOMO = (By.XPATH, '{results['CHICKEN_STEAM_MOMO']}')")

        # Step 6: Find increment button
        print("[6/8] Finding increment button...")
        increment_selectors = [
            "//button[contains(., '+')]",
            "//button[contains(@class, 'increment')]",
            "//span[text()='+']/parent::button",
            "//button[contains(@aria-label, 'increase')]",
        ]

        for selector in increment_selectors:
            try:
                elem = driver.find_element(By.XPATH, selector)
                if elem.is_displayed():
                    results['CHICKEN_STEAM_MOMO_INCREMENT'] = selector
                    print(f"   ✓ Found: {selector}")
                    driver.execute_script("arguments[0].click();", elem)
                    time.sleep(1)
                    break
            except:
                continue

        if not results['CHICKEN_STEAM_MOMO_INCREMENT']:
            print("   ⚠ Not found")
            summary_text.append("⚠ CHICKEN_STEAM_MOMO_INCREMENT: Not found - needs manual XPath")
        else:
            summary_text.append(f"✓ CHICKEN_STEAM_MOMO_INCREMENT = (By.XPATH, '{results['CHICKEN_STEAM_MOMO_INCREMENT']}')")

        # Step 7: Find Add to Bag - THE CRITICAL ONE
        print("[7/8] Finding Add to Bag button (CRITICAL)...")

        # Print all buttons for debugging
        print("   Analyzing all buttons on page...")
        all_buttons = driver.find_elements(By.TAG_NAME, "button")
        button_info = []
        for idx, btn in enumerate(all_buttons):
            try:
                if btn.is_displayed():
                    text = btn.text.strip().lower()
                    if 'add' in text or 'bag' in text or 'cart' in text:
                        button_info.append(f"      Button {idx}: '{btn.text}' - Class: {btn.get_attribute('class')}")
            except:
                pass

        if button_info:
            print("\n   Found potential Add to Bag buttons:")
            for info in button_info:
                print(info)

        add_to_bag_selectors = [
            "//button[contains(., 'Add to Bag')]",
            "//button[contains(., 'Add to bag')]",
            "//button[contains(., 'ADD TO BAG')]",
            "//span[contains(., 'Add to Bag')]/ancestor::button",
            "//button//span[contains(., 'Add to Bag')]",
            "//div[contains(@class, 'modal')]//button[contains(., 'Add')]",
            "//button[contains(@class, 'add-to-bag')]",
            "//button[contains(@class, 'btn-add')]",
        ]

        for selector in add_to_bag_selectors:
            try:
                elem = driver.find_element(By.XPATH, selector)
                if elem.is_displayed():
                    results['ADD_TO_BAG'] = selector
                    print(f"\n   ✓ Found: {selector}")

                    # Try to click
                    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", elem)
                    time.sleep(1)
                    driver.execute_script("arguments[0].click();", elem)
                    time.sleep(2)
                    driver.save_screenshot("auto_step7_after_add.png")
                    break
            except Exception as e:
                continue

        if not results['ADD_TO_BAG']:
            print("\n   ❌ ADD TO BAG BUTTON NOT FOUND!")
            print("   This is the critical element that's failing.")
            print("   Taking screenshot for manual inspection...")
            driver.save_screenshot("auto_FAILED_add_to_bag.png")

            # Save page source
            with open("page_source_modal.html", "w", encoding="utf-8") as f:
                f.write(driver.page_source)

            summary_text.append("❌ ADD_TO_BAG: NOT FOUND - MANUAL INSPECTION REQUIRED!")
            summary_text.append("   → Check screenshot: auto_FAILED_add_to_bag.png")
            summary_text.append("   → Check page source: page_source_modal.html")
            summary_text.append("   → Manually inspect and copy XPath")
        else:
            summary_text.append(f"✓ ADD_TO_BAG = (By.XPATH, '{results['ADD_TO_BAG']}')")

        # Step 8: Find View Bag
        print("[8/8] Finding View Bag button...")
        view_bag_selectors = [
            "//span[contains(., 'View Bag')]",
            "//button[contains(., 'View Bag')]",
            "//a[contains(., 'View Bag')]",
        ]

        for selector in view_bag_selectors:
            try:
                elem = driver.find_element(By.XPATH, selector)
                if elem.is_displayed():
                    results['VIEW_BAG'] = selector
                    print(f"   ✓ Found: {selector}")
                    break
            except:
                continue

        if not results['VIEW_BAG']:
            summary_text.append("⚠ VIEW_BAG: Not found - needs manual XPath")
        else:
            summary_text.append(f"✓ VIEW_BAG = (By.XPATH, '{results['VIEW_BAG']}')")

        # Generate summary
        print("\n" + "="*70)
        print("SUMMARY - COPY THIS INTO YOUR homepagelocators.py")
        print("="*70)

        print("\nfrom selenium.webdriver.common.by import By\n")
        print("class HomePageLocators:")

        for line in summary_text:
            print(f"    {line}")

        # Save to file
        with open("LOCATORS_SUMMARY.txt", "w") as f:
            f.write("="*70 + "\n")
            f.write("FOODMANDU LOCATORS - COPY THIS INTO homepagelocators.py\n")
            f.write("="*70 + "\n\n")
            f.write("from selenium.webdriver.common.by import By\n\n")
            f.write("class HomePageLocators:\n")
            for line in summary_text:
                f.write(f"    {line}\n")

            f.write("\n\n" + "="*70 + "\n")
            f.write("SCREENSHOTS SAVED:\n")
            f.write("="*70 + "\n")
            f.write("- auto_step1_homepage.png\n")
            f.write("- auto_step3_results.png\n")
            f.write("- auto_step4_menu.png\n")
            f.write("- auto_step5_modal.png\n")
            f.write("- auto_step7_after_add.png (if successful)\n")
            f.write("- auto_FAILED_add_to_bag.png (if failed)\n")
            f.write("- page_source_modal.html (if Add to Bag failed)\n")

        print("\n" + "="*70)
        print("✓ Summary saved to: LOCATORS_SUMMARY.txt")
        print("✓ Screenshots saved in current directory")
        print("="*70)

        print("\n\nKeeping browser open for 30 seconds for manual inspection...")
        print("Check the modal and Add to Bag button manually if needed!")
        time.sleep(30)

    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
        driver.save_screenshot("auto_error.png")

    finally:
        print("\nClosing browser...")
        driver.quit()
        print("\n✓ Done! Check LOCATORS_SUMMARY.txt for results.")

if __name__ == "__main__":
    find_locators()