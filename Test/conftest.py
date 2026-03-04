import logger
import pytest
import yaml
from selenium import webdriver

from utils import driver_factory
from utils.logger import get_logger
from utils.driver_factory import get_driver


log = get_logger()

@pytest.fixture(scope="session")
def config():
    with open('configs\config.yaml') as file:
        return yaml.safe_load(file)

@pytest.fixture(scope="function")
def driver(config):
    log.info("Launching browser")
    driver = get_driver(config['browser'])
    driver.maximize_window()
    driver.get(config["base_url"])
    yield driver
    driver.quit()