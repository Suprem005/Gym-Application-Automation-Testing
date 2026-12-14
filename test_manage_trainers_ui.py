
import uuid
import re

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = "http://localhost:5174"

ADMIN_EMAIL = "admin@gym.com"
ADMIN_PASSWORD = "123456"

NEW_PASSWORD = "Gym@12345"


def clear_session(driver):
    driver.delete_all_cookies()
    driver.execute_script("""
        window.localStorage.clear();
        window.sessionStorage.clear();
    """)


def admin_login(driver, wait):

    driver.get(BASE_URL)

    email = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "input[type='email']")
        )
    )
    email.send_keys(ADMIN_EMAIL)

    password = driver.find_element(
        By.CSS_SELECTOR, "input[type='password']"
    )
    password.send_keys(ADMIN_PASSWORD)

    driver.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    ).click()

    wait.until(EC.url_contains("/admin"))

    print("Admin login successful!")


def get_temporary_password(driver, wait):

    # Wait for temporary password popup
    popup = wait.until(
        lambda d: next(
            (
                element for element in d.find_elements(
                    By.CLASS_NAME, "modal-overlay"
                )
                if element.is_displayed()
                and "temporary password" in element.text.lower()
            ),
            False
        )
    )

    popup_text = popup.text

    # Extract password from popup text
    match = re.search(
        r"Temporary Password\s*:?\s*(\S+)",
        popup_text,
        re.IGNORECASE
    )

    if match:
        temporary_password = match.group(1).strip()
    else:
        # Try reading password from visible input
        inputs = popup.find_elements(By.TAG_NAME, "input")

        temporary_password = ""

        for field in inputs:
            value = field.get_attribute("value")
            if value:
                temporary_password = value.strip()
                break

    if not temporary_password:
        raise AssertionError(
            "Temporary password could not be captured. "
            f"Popup text: {popup_text}"
        )

    print("Temporary password captured successfully!")

    # Click Copy button if available
    copy_buttons = popup.find_elements(
        By.XPATH, ".//button[contains(translate(., "
        "'ABCDEFGHIJKLMNOPQRSTUVWXYZ', "
        "'abcdefghijklmnopqrstuvwxyz'), 'copy')]"
    )

    if copy_buttons:
        copy_buttons[0].click()
        print("Copy button clicked!")

    # Close popup if a Close / Done button exists
    close_buttons = popup.find_elements(
        By.XPATH,
        ".//button[contains(., 'Done') or "
        "contains(., 'Close') or contains(., 'OK')]"
    )

    if close_buttons:
        close_buttons[0].click()

    return temporary_password


def test_manage_trainers():

    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 20)

    unique_email = (
        f"trainer_{uuid.uuid4().hex[:6]}@example.com"
    )

    try:

        driver.maximize_window()

        # ==================================
        # 1. ADMIN LOGIN
        # ==================================

        admin_login(driver, wait)

        # ==================================
        # 2. MANAGE TRAINERS
        # ==================================

        manage_trainers = wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//*[normalize-space()='Manage Trainers']"
                )
            )
        )

        manage_trainers.click()

        print("Manage Trainers opened!")

        # ==================================
        # 3. CREATE TRAINER
        # ==================================

        add_trainer = wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//button[contains(., 'Add Trainer')]"
                )
            )
        )

        add_trainer.click()

        name = wait.until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//label[contains(., 'Full Name')]/following::input[1]"
                )
            )
        )

        name.send_keys("UI Automation Trainer")

        email = driver.find_element(
            By.XPATH,
            "//label[contains(., 'Email')]/following::input[1]"
        )
        email.send_keys(unique_email)

        experience = driver.find_element(
            By.XPATH,
            "//label[contains(., 'Experience')]/following::input[1]"
        )
        experience.send_keys("3 years")

        specialization = driver.find_element(
            By.XPATH,
            "//label[contains(., 'Specialization')]/following::input[1]"
        )
        specialization.send_keys("Weight Training")

        create_button = wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//button[contains(., 'Create Trainer')]"
                )
            )
        )

        create_button.click()

        print("Trainer creation submitted!")

        # ==================================
        # 4. CAPTURE TEMPORARY PASSWORD
        # ==================================

        temporary_password = get_temporary_password(
            driver, wait
        )

        print("Temporary password received!")

        # ==================================
        # 5. TRAINER LOGIN
        # ==================================

        # Clear admin session before trainer login
        clear_session(driver)

        driver.get(BASE_URL)

        trainer_email = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "input[type='email']")
            )
        )

        trainer_email.send_keys(unique_email)

        trainer_password = driver.find_element(
            By.CSS_SELECTOR, "input[type='password']"
        )

        trainer_password.send_keys(temporary_password)

        driver.find_element(
            By.CSS_SELECTOR, "button[type='submit']"
        ).click()

        print("Trainer login submitted!")

        # ==================================
        # 6. CHANGE PASSWORD
        # ==================================

        password_fields = wait.until(
            lambda d: (
                fields
                if len(fields := [
                    f for f in d.find_elements(
                        By.CSS_SELECTOR,
                        "input[type='password']"
                    )
                    if f.is_displayed()
                ]) >= 2
                else False
            )
        )

        if len(password_fields) >= 3:

            # Current password
            password_fields[0].send_keys(
                temporary_password
            )

            # New password
            password_fields[1].send_keys(
                NEW_PASSWORD
            )

            # Confirm password
            password_fields[2].send_keys(
                NEW_PASSWORD
            )

        else:

            # New password
            password_fields[0].send_keys(
                NEW_PASSWORD
            )

            # Confirm password
            password_fields[1].send_keys(
                NEW_PASSWORD
            )

        change_button = wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//button[contains(., 'Change Password') "
                    "or contains(., 'Update Password') "
                    "or contains(., 'Save Changes')]"
                )
            )
        )

        change_button.click()

        print("Password change submitted!")

        # Wait until password form disappears
        wait.until(
            lambda d: not any(
                field.is_displayed()
                for field in d.find_elements(
                    By.CSS_SELECTOR,
                    "input[type='password']"
                )
            )
        )

        print("Trainer password changed successfully!")

        # ==================================
        # 7. ADMIN LOGIN AGAIN
        # ==================================

        clear_session(driver)

        admin_login(driver, wait)

        # ==================================
        # 8. OPEN MANAGE TRAINERS AGAIN
        # ==================================

        manage_trainers = wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//*[normalize-space()='Manage Trainers']"
                )
            )
        )

        manage_trainers.click()

        # ==================================
        # 9. FIND NEW TRAINER
        # ==================================

        trainer_row = wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    f"//tr[.//*[contains(text(), '{unique_email}')]]"
                )
            )
        )

        print("New trainer found!")

        # ==================================
        # 10. UPDATE TRAINER
        # ==================================

        edit_button = trainer_row.find_element(
            By.XPATH,
            ".//td[last()]//button[1]"
        )

        driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            edit_button
        )

        wait.until(
            EC.element_to_be_clickable(edit_button)
        )

        edit_button.click()

        name = wait.until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//label[contains(., 'Full Name')]/following::input[1]"
                )
            )
        )

        name.clear()
        name.send_keys("Updated UI Trainer")

        experience = driver.find_element(
            By.XPATH,
            "//label[contains(., 'Experience')]/following::input[1]"
        )

        experience.clear()
        experience.send_keys("5 years")

        specialization = driver.find_element(
            By.XPATH,
            "//label[contains(., 'Specialization')]/following::input[1]"
        )

        specialization.clear()
        specialization.send_keys("Personal Training")

        save_button = wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//button[contains(., 'Save Changes')]"
                )
            )
        )

        save_button.click()

        wait.until(
            EC.invisibility_of_element_located(
                (By.CLASS_NAME, "modal-overlay")
            )
        )

        wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    f"//tr[.//*[contains(text(), 'Updated UI Trainer') "
                    f"and contains(text(), 'Updated UI Trainer')]]"
                )
            )
        )

        print("Trainer updated successfully!")

        # ==================================
        # 11. DELETE TRAINER
        # ==================================

        trainer_row = wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    f"//tr[.//*[contains(text(), '{unique_email}')]]"
                )
            )
        )

        delete_button = trainer_row.find_element(
            By.XPATH,
            ".//td[last()]//button[2]"
        )

        driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            delete_button
        )

        wait.until(
            EC.element_to_be_clickable(delete_button)
        )

        delete_button.click()

        print("Delete confirmation opened!")

        confirm_delete = wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//button[normalize-space()='Delete']"
                )
            )
        )

        confirm_delete.click()

        wait.until(
            EC.invisibility_of_element_located(
                (
                    By.XPATH,
                    f"//tr[.//*[contains(text(), '{unique_email}')]]"
                )
            )
        )

        print("Trainer deleted successfully!")

    finally:

        driver.quit()
