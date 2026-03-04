import pytest

from POM.ClaimPage import ClaimPage
from POM.Loginpage import LoginPage
from POM.UserProfilePage import UserProfilePage
from POM.LeavePage import LeavePage
from utils.ExcelReader import ExcelUtils

@pytest.mark.smoke
def test_home_url_accessibility(driver,config):
    login = LoginPage(driver)
    assert driver.current_url.__contains__("https://opensource-demo.orangehrmlive.com")
    assert login.logo_check() is True


def test_login_with_multiple_credentials(driver,config)):
    driver = setup
    login = LoginPage(driver)
    excel = ExcelUtils("testdata/login_data.xlsx")

    rows = excel.get_row_count()

    for r in range(2, rows + 1):   # Start from row 2
        username = excel.read_data(r, 1)
        password = excel.read_data(r, 2)
        expected = excel.read_data(r, 3)
        login.login_to_application(config["username"], config["password"])


def test_validate_presence_of_login_field(driver,config):
    login = LoginPage(driver)
    assert login.input_field_validation("username") is True
    assert login.input_field_validation("password") is True
    assert login.input_field_validation("login_button") is True

def test_validate_forgot_password_functionality(driver,config):
    login = LoginPage(driver)
    assert login.forgot_password_link_functionality().__contains__("A reset password link has been sent to you via email")

def test_validate_main_menu_list(driver,config):
    login = LoginPage(driver)
    login.login_to_application(config["username"], config["password"])
    assert driver.current_url.__contains__("dashboard")
    testdata = login.get_main_menu_list()
    print("testdata", testdata)
    assert login.validate_main_menu_list() is True

def test_validate_new_user_creation(driver,config):
    login = LoginPage(driver)
    login.login_to_application(config["username"], config["password"])
    assert driver.current_url.__contains__("dashboard")
    login.navigate_to_user_management()
    assert login.verify_user_creation(config["new_username"]) is True


def test_create_new_user_and_verify_login(driver,config):
    login = LoginPage(driver)
    login.login_to_application(config["username"], config["password"])
    assert driver.current_url.__contains__("dashboard")
    login.navigate_to_user_management()
    login.click_add_user_button()
    login.add_user_role('ESS')
    login.add_status('Enabled')
    login.enter_employee_name(config["employee_name"])
    login.enter_new_username(config["new_username"])
    login.enter_new_password(config["new_password"])
    login.confirm_new_password(config["new_password"])
    login.click_save_button()
    login.verify_user_creation(config["new_username"])
    login.click_logout_button()
    login.enter_username(config["new_username"])
    login.enter_password(config["new_password"])
    login.click_login_btn()
    assert driver.current_url.__contains__("dashboard")

def test_validate_myinfo_accessibility(driver,config):
    login = LoginPage(driver)
    userprofile = UserProfilePage(driver)
    login.login_to_application(config["username"], config["password"])
    userprofile.click_myinfo_menu()
    userprofile.get_myinfo_menulist()
    assert userprofile.validate_myinfo_menu_list() is True

def test_validate_leave_assignment_functionality(driver,config):
    login = LoginPage(driver)
    leave = LeavePage(driver)
    login.login_to_application(config["username"], config["password"])
    leave.click_leave_menu()
    leave.click_assign_leave()
    leave.fill_assign_leave_form()
    assert leave.validate_leave_assignment_functionality() is True


def test_validate_claim_creation_functionality(driver,config):
    login = LoginPage(driver)
    claim = ClaimPage(driver)
    login.login_to_application(config["username"], config["password"])
    claim.initiate_claim()
    claim.click_submit_claim()
    claim.create_claim_request()
    claim.add_expense_details()
    assert claim.validate_claim_presence_in_employee_tab() is True


