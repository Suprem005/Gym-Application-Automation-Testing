import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


options = Options()
options.add_experimental_option("detach",True)

driver = webdriver.Chrome(options=options)
driver.maximize_window()
driver.get("http://localhost:5173")


ww = WebDriverWait(driver,10)

time.sleep(2)

login_email = ww.until(EC.element_to_be_clickable((By.ID,"login-email")))
login_email.send_keys("admin@gym.com")

login_password = ww.until(EC.element_to_be_clickable((By.ID,"login-password")))
login_password.send_keys("Admin@123")

time.sleep(3)

signin_button = driver.find_element(By.XPATH,'/html/body/div/div/div/form/button')
signin_button.click()

time.sleep(2)

manage_client_button = driver.find_element(By.XPATH,'//*[@id="root"]/div/aside/nav/a[3]')
manage_client_button.click()

#! Add client
time.sleep(1)
add_client_button = driver.find_element(By.XPATH, '//*[@id="root"]/div/main/div/div[2]/button')
add_client_button.click()

#Add client form fill
add_FullName = ww.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'input.form-input:not([type])')))
add_FullName.send_keys("Naammuna Rai")

add_Email = ww.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '#root > div.app-layout > main.main-content > div.fade-in > div.modal-overlay:nth-of-type(4) > div.modal > form > div.modal-body:nth-of-type(1) > div.form-row:nth-of-type(1) > div.form-group:nth-of-type(2) > input.form-input')))
client_email = 'naammuna@gym.com'
add_Email.send_keys(client_email)

add_Age = ww.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '#root > div.app-layout > main.main-content > div.fade-in > div.modal-overlay:nth-of-type(4) > div.modal > form > div.modal-body:nth-of-type(1) > div.form-row:nth-of-type(2) > div.form-group:nth-of-type(1) > input.form-input')))
add_Age.send_keys("22")

select_fields = driver.find_elements(By.CSS_SELECTOR, "select.form-select")

add_Gender = ww.until(EC.element_to_be_clickable((By.CSS_SELECTOR,'#root > div.app-layout > main.main-content > div.fade-in > div.modal-overlay:nth-of-type(4) > div.modal > form > div.modal-body:nth-of-type(1) > div.form-row:nth-of-type(2) > div.form-group:nth-of-type(2) > select.form-select')))
Select(add_Gender).select_by_visible_text("Female")

add_Height = ww.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '#root > div.app-layout > main.main-content > div.fade-in > div.modal-overlay:nth-of-type(4) > div.modal > form > div.modal-body:nth-of-type(1) > div.form-row:nth-of-type(3) > div.form-group:nth-of-type(1) > input.form-input')))
add_Height.send_keys("178")

add_Weight = ww.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '#root > div.app-layout > main.main-content > div.fade-in > div.modal-overlay:nth-of-type(4) > div.modal > form > div.modal-body:nth-of-type(1) > div.form-row:nth-of-type(3) > div.form-group:nth-of-type(2) > input.form-input')))
add_Weight.send_keys("60")

add_FitnessGoals = ww.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '#root > div.app-layout > main.main-content > div.fade-in > div.modal-overlay:nth-of-type(4) > div.modal > form > div.modal-body:nth-of-type(1) > div.form-group:nth-of-type(4) > input.form-input')))
add_FitnessGoals.send_keys("Weight Loss, Muscle Gain")

add_InjuriesNotes = ww.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '#root > div.app-layout > main.main-content > div.fade-in > div.modal-overlay:nth-of-type(4) > div.modal > form > div.modal-body:nth-of-type(1) > div.form-group:nth-of-type(5) > textarea.form-textarea')))
add_InjuriesNotes.send_keys("I am in love with my trainer Supreme Shrestha <3...")

add_Membership = ww.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '#root > div.app-layout > main.main-content > div.fade-in > div.modal-overlay:nth-of-type(4) > div.modal > form > div.modal-body:nth-of-type(1) > div.form-row:nth-of-type(6) > div.form-group:nth-of-type(1) > select.form-select')))
Select(add_Membership).select_by_visible_text("Gold")

add_AssignTrainer = ww.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '#root > div.app-layout > main.main-content > div.fade-in > div.modal-overlay:nth-of-type(4) > div.modal > form > div.modal-body:nth-of-type(1) > div.form-row:nth-of-type(6) > div.form-group:nth-of-type(2) > select.form-select')))
Select(add_AssignTrainer).select_by_visible_text("Supreme Shrestha")

create_client_button = driver.find_element(By.XPATH, '//*[@id="root"]/div/main/div/div[4]/div/form/div[2]/button[2]')
create_client_button.click()

time.sleep(3)
#generated password
generated_password = ww.until(EC.visibility_of_element_located(
    (By.XPATH,'//*[@id="root"]/div/main/div/div[4]/div/div[2]/div[2]/div[2]/code')
)
).text

#got it
got_it_close_button = driver.find_element(By.XPATH,'/html/body/div/div/main/div/div[4]/div/div[3]/button')
got_it_close_button.click()

#getting client email from table but might not be feasible if table is order is messed.
# created_client_email = ww.until(EC.visibility_of_element_located(
#     (By.XPATH,'//*[@id="root"]/div/main/div/div[3]/table/tbody/tr[1]/td[2]')
# )
# ).text


print(generated_password)
print(client_email)

# logout
logout_button = ww.until(
    EC.element_to_be_clickable((By.CLASS_NAME,'logout-btn'))
)
logout_button.click()

# Login using newly created client credentials

# Locate email field again
client_login_email = ww.until(
    EC.element_to_be_clickable((By.ID, 'login-email'))
)
client_login_email.clear()
client_login_email.send_keys(client_email)

client_login_password = ww.until(EC.element_to_be_clickable((By.ID, 'login-password')))
client_login_password.clear()
client_login_password.send_keys(generated_password)

time.sleep(3)

client_signin_button = ww.until(EC.element_to_be_clickable(
    (By.XPATH,'/html/body/div/div/div/form/button')
)
)
client_signin_button.click()
time.sleep(2)

#new password set of client

#current password
current_client_password = ww.until(EC.element_to_be_clickable(
    (By.XPATH, '//*[@id="root"]/div/div/form/div[1]/input')
)
)
current_client_password.send_keys(generated_password)

#new password
new_client_password = ww.until(EC.element_to_be_clickable(
    (By.XPATH, '//*[@id="root"]/div/div/form/div[2]/input')
)
)
client_set_password = 'Naammuna@123'
new_client_password.send_keys(client_set_password)

#confirm new password
confirm_client_password = ww.until(EC.element_to_be_clickable(
    (By.XPATH, '//*[@id="root"]/div/div/form/div[4]/input')
)
)
confirm_client_password.send_keys(client_set_password)

time.sleep(3)

#change password button
change_password_button = ww.until(
    EC.element_to_be_clickable(
        (By.XPATH,'//*[@id="root"]/div/div/form/button')
    )
)
change_password_button.click()

time.sleep(4)
#logout
logout_button = ww.until(
    EC.element_to_be_clickable((By.CLASS_NAME,'logout-btn'))
)
logout_button.click()
time.sleep(3)
driver.close()