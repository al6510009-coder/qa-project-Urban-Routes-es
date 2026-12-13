import data
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


# no modificar
def retrieve_phone_code(driver) -> str:
    """Este código devuelve un número de confirmación de teléfono y lo devuelve como un string.
    Utilízalo cuando la aplicación espere el código de confirmación para pasarlo a tus pruebas.
    El código de confirmación del teléfono solo se puede obtener después de haberlo solicitado en la aplicación."""

    import json
    import time
    from selenium.common import WebDriverException

    code = None
    for i in range(10):
        try:
            logs = [log["message"] for log in driver.get_log('performance') if log.get("message")
                    and 'api/v1/number?number' in log.get("message")]
            for log in reversed(logs):
                message_data = json.loads(log)["message"]
                body = driver.execute_cdp_cmd(
                    'Network.getResponseBody',
                    {'requestId': message_data["params"]["requestId"]}
                )
                code = ''.join([x for x in body['body'] if x.isdigit()])
        except WebDriverException:
            time.sleep(1)
            continue

        if not code:
            raise Exception(
                "No se encontró el código de confirmación del teléfono.\n"
                "Utiliza 'retrieve_phone_code' solo después de haber solicitado el código en tu aplicación."
            )
        return code


class UrbanRoutesPage:

    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')

    button_taxi = (By.CSS_SELECTOR, "button.button.round")
    comfort_tariff_button = (By.CSS_SELECTOR, "img[alt='Comfort']")

    click_phone_number = (By.CLASS_NAME, "np-text")
    phone_field = (By.ID, 'phone')
    next_button = (By.CSS_SELECTOR, "button.button.full[type='submit']")

    phone_code = (By.XPATH, "//input[@placeholder='xxxx']")
    button_next_code_phone = (
        By.XPATH,
        "//button[@type='submit' and contains(text(), 'Confirmar')]"
    )

    payment_method = (By.CLASS_NAME, "pp-text")
    add_a_card = (
        By.XPATH,
        "//div[contains(@class, 'pp-row') and .//div[text()='Agregar tarjeta']]"
    )

    card_number_field = (
        By.CSS_SELECTOR,
        ".section.unusual .card-number-input input"
    )
    card_cvv_field = (
        By.CSS_SELECTOR,
        ".section.unusual .card-code-input input"
    )
    next_button_add = (
        By.XPATH,
        "//div[contains(@class, 'section') and contains(@class, 'unusual')]"
        "//button[@type='submit' and normalize-space()='Agregar']"
    )

    close_payment_method = (
        By.XPATH,
        "//div[contains(@class,'section') and contains(@class,'active') "
        "and .//div[@class='head' and text()='Método de pago']]"
        "/button[@class='close-button section-close']"
    )

    message_field = (By.ID, 'comment')

    blanket_and_handkerchiefs = (
        By.XPATH,
        "//div[@class='r-sw-container' and .//div[text()='Manta y pañuelos']]"
        "//span[@class='slider round']"
    )

    to_order_ice_cream = (
        By.XPATH,
        "//div[text()='Helado']/..//div[contains(@class,'counter-plus')]"
    )

    modal_button_to_search_for_a_taxi = (
        By.XPATH,
        "//button[@class='smart-button' and "
        ".//span[normalize-space()='Pedir un taxi']]"
    )

    taxi_order_modal = (By.CLASS_NAME, "order-body")

    driver_information = (
        By.XPATH,
        "//div[@class='order-body']//div[@class='order-btn-group']"
        "[.//div[@class='order-btn-rating']]/div[2]"
    )

    active_tariff_title = (
        By.CSS_SELECTOR,
        ".tcard.active .tcard-title"
    )

    phone_number_text = (By.CLASS_NAME, "np-text")
    payment_method_value = (By.CLASS_NAME, "pp-value-text")

    blanket_switch_input = (
        By.XPATH,
        "//div[text()='Manta y pañuelos']/following::input"
        "[contains(@class,'switch-input')][1]"
    )

    ice_cream_counter_value = (
        By.XPATH,
        "//div[text()='Helado']/..//div[@class='counter-value']"
    )

    driver_rating = (
        By.CLASS_NAME,
        "order-btn-rating"
    )

    def __init__(self, driver):
        self.driver = driver

    def set_from(self, from_address):
        from_input = WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.from_field)
        )
        from_input.send_keys(from_address)

    def set_to(self, to_address):
        self.driver.find_element(*self.to_field).send_keys(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def select_button_taxi_click(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.button_taxi)
        ).click()

    def select_comfort_tariff(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                self.comfort_tariff_button
            )
        ).click()

    def select_phone_a_number(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                self.click_phone_number
            )
        ).click()

    def set_phone_number(self, phone_number):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                self.phone_field
            )
        ).send_keys(phone_number)

    def click_next_button(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                self.next_button
            )
        ).click()

    def set_phone_code(self, phone_code):
        self.driver.find_element(*self.phone_code).send_keys(phone_code)

    def click_button_next_code_phone(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                self.button_next_code_phone
            )
        ).click()

    def click_payment_method(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.invisibility_of_element_located(
                (By.CLASS_NAME, "overlay")
            )
        )

        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                self.payment_method
            )
        ).click()

    def click_add_a_card(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                self.add_a_card
            )
        ).click()

        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                (By.CSS_SELECTOR, ".section.active .card-wrapper")
            )
        )

    def set_card_number(self, card_number):
        card_field = WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                self.card_number_field
            )
        )
        card_field.send_keys(card_number)

    def set_card_cvv(self, card_cvv):
        cvv_field = WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                self.card_cvv_field
            )
        )
        cvv_field.send_keys(card_cvv)
        cvv_field.send_keys(Keys.TAB)

    def click_add_card_button(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                self.next_button_add
            )
        ).click()

    def close_payment_method_window(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                self.close_payment_method
            )
        ).click()

    def set_message(self, message):
        self.driver.find_element(*self.message_field).send_keys(message)

    def set_blanket_and_handkerchiefs(self):
        if not self.is_blanket_and_handkerchiefs_selected():
            WebDriverWait(self.driver, 10).until(
                expected_conditions.element_to_be_clickable(
                    self.blanket_and_handkerchiefs
                )
            ).click()

    def set_to_order_ice_cream(self):
        for _ in range(2):
            WebDriverWait(self.driver, 10).until(
                expected_conditions.element_to_be_clickable(
                    self.to_order_ice_cream
                )
            ).click()

    def is_taxi_order_modal_displayed(self):
        return WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.taxi_order_modal)
        ).is_displayed()

    def click_reserve_button(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                self.modal_button_to_search_for_a_taxi
            )
        ).click()

    def wait_for_driver_information(self):
        return WebDriverWait(self.driver, 30).until(
            expected_conditions.visibility_of_element_located(
                self.driver_information
            )
        )

    def get_selected_tariff(self):
        return self.driver.find_element(
            *self.active_tariff_title
        ).text

    def get_phone_number(self):
        return self.driver.find_element(
            *self.phone_number_text
        ).text

    def get_payment_method(self):
        return self.driver.find_element(
            *self.payment_method_value
        ).text

    def get_message(self):
        return self.driver.find_element(
            *self.message_field
        ).get_property('value')

    def is_blanket_and_handkerchiefs_selected(self):
        return self.driver.find_element(
            *self.blanket_switch_input
        ).get_property('checked')

    def get_ice_cream_amount(self):
        return int(
            self.driver.find_element(
                *self.ice_cream_counter_value
            ).text
        )

    def get_driver_rating(self):
        return WebDriverWait(self.driver, 40).until(
            expected_conditions.visibility_of_element_located(
                self.driver_rating
            )
        ).text

class TestUrbanRoutes:

    driver = None

    @classmethod
    def setup_class(cls):
        # no lo modifiques, ya que necesitamos un registro adicional
        # habilitado para recuperar el código de confirmación del teléfono
        options = webdriver.ChromeOptions()
        options.set_capability(
            "goog:loggingPrefs",
            {'performance': 'ALL'}
        )
        cls.driver = webdriver.Chrome(options=options)

    def test_set_route(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)

        routes_page.set_from(data.address_from)
        routes_page.set_to(data.address_to)

        assert routes_page.get_from() == data.address_from
        assert routes_page.get_to() == data.address_to

    def test_set_comfort_tariff(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)

        routes_page.set_from(data.address_from)
        routes_page.set_to(data.address_to)

        routes_page.select_button_taxi_click()
        routes_page.select_comfort_tariff()

        assert routes_page.get_selected_tariff() == 'Comfort'

    def test_set_phone_number(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)

        routes_page.set_from(data.address_from)
        routes_page.set_to(data.address_to)

        routes_page.select_button_taxi_click()
        routes_page.select_comfort_tariff()
        routes_page.select_phone_a_number()
        routes_page.set_phone_number(data.phone_number)
        routes_page.click_next_button()

        code_phone = retrieve_phone_code(self.driver)
        routes_page.set_phone_code(code_phone)
        routes_page.click_button_next_code_phone()

        assert routes_page.get_phone_number() == data.phone_number

    def test_set_card_number_field(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)

        routes_page.set_from(data.address_from)
        routes_page.set_to(data.address_to)

        routes_page.select_button_taxi_click()
        routes_page.select_comfort_tariff()
        routes_page.select_phone_a_number()
        routes_page.set_phone_number(data.phone_number)
        routes_page.click_next_button()

        code_phone = retrieve_phone_code(self.driver)
        routes_page.set_phone_code(code_phone)
        routes_page.click_button_next_code_phone()

        routes_page.click_payment_method()
        routes_page.click_add_a_card()
        routes_page.set_card_number(data.card_number)
        routes_page.set_card_cvv(data.card_code)
        routes_page.click_add_card_button()
        routes_page.close_payment_method_window()

        assert routes_page.get_payment_method() == 'Tarjeta'

    def test_write_a_message_for_the_driver(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)

        routes_page.set_from(data.address_from)
        routes_page.set_to(data.address_to)

        routes_page.select_button_taxi_click()
        routes_page.select_comfort_tariff()
        routes_page.select_phone_a_number()
        routes_page.set_phone_number(data.phone_number)
        routes_page.click_next_button()

        code_phone = retrieve_phone_code(self.driver)
        routes_page.set_phone_code(code_phone)
        routes_page.click_button_next_code_phone()

        routes_page.click_payment_method()
        routes_page.click_add_a_card()
        routes_page.set_card_number(data.card_number)
        routes_page.set_card_cvv(data.card_code)
        routes_page.click_add_card_button()
        routes_page.close_payment_method_window()

        routes_page.set_message(data.message_for_driver)

        assert routes_page.get_message() == data.message_for_driver

    def test_ask_for_a_blanket_and_tissues(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)

        routes_page.set_from(data.address_from)
        routes_page.set_to(data.address_to)

        routes_page.select_button_taxi_click()
        routes_page.select_comfort_tariff()
        routes_page.select_phone_a_number()
        routes_page.set_phone_number(data.phone_number)
        routes_page.click_next_button()

        code_phone = retrieve_phone_code(self.driver)
        routes_page.set_phone_code(code_phone)
        routes_page.click_button_next_code_phone()

        routes_page.click_payment_method()
        routes_page.click_add_a_card()
        routes_page.set_card_number(data.card_number)
        routes_page.set_card_cvv(data.card_code)
        routes_page.click_add_card_button()
        routes_page.close_payment_method_window()

        routes_page.set_message(data.message_for_driver)
        routes_page.set_blanket_and_handkerchiefs()

        assert routes_page.is_blanket_and_handkerchiefs_selected()

    def test_order_2_ice_creams(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)

        routes_page.set_from(data.address_from)
        routes_page.set_to(data.address_to)

        routes_page.select_button_taxi_click()
        routes_page.select_comfort_tariff()
        routes_page.select_phone_a_number()
        routes_page.set_phone_number(data.phone_number)
        routes_page.click_next_button()

        code_phone = retrieve_phone_code(self.driver)
        routes_page.set_phone_code(code_phone)
        routes_page.click_button_next_code_phone()

        routes_page.click_payment_method()
        routes_page.click_add_a_card()
        routes_page.set_card_number(data.card_number)
        routes_page.set_card_cvv(data.card_code)
        routes_page.click_add_card_button()
        routes_page.close_payment_method_window()

        routes_page.set_message(data.message_for_driver)
        routes_page.set_blanket_and_handkerchiefs()
        routes_page.set_to_order_ice_cream()

        assert routes_page.get_ice_cream_amount() == 2

    def test_the_modal_for_searching_for_a_taxi_appears(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)

        routes_page.set_from(data.address_from)
        routes_page.set_to(data.address_to)


        routes_page.select_button_taxi_click()
        routes_page.select_comfort_tariff()
        routes_page.select_phone_a_number()
        routes_page.set_phone_number(data.phone_number)
        routes_page.click_next_button()

        code_phone = retrieve_phone_code(self.driver)
        routes_page.set_phone_code(code_phone)
        routes_page.click_button_next_code_phone()

        routes_page.click_payment_method()
        routes_page.click_add_a_card()
        routes_page.set_card_number(data.card_number)
        routes_page.set_card_cvv(data.card_code)
        routes_page.click_add_card_button()
        routes_page.close_payment_method_window()

        routes_page.set_message(data.message_for_driver)

        routes_page.click_reserve_button()

        assert routes_page.is_taxi_order_modal_displayed()


    def test_driver_rating(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)

        routes_page.set_from(data.address_from)
        routes_page.set_to(data.address_to)


        routes_page.select_button_taxi_click()
        routes_page.select_comfort_tariff()
        routes_page.select_phone_a_number()
        routes_page.set_phone_number(data.phone_number)
        routes_page.click_next_button()

        code_phone = retrieve_phone_code(self.driver)
        routes_page.set_phone_code(code_phone)
        routes_page.click_button_next_code_phone()

        routes_page.click_payment_method()
        routes_page.click_add_a_card()
        routes_page.set_card_number(data.card_number)
        routes_page.set_card_cvv(data.card_code)
        routes_page.click_add_card_button()
        routes_page.close_payment_method_window()

        routes_page.set_message(data.message_for_driver)

        routes_page.click_reserve_button()

        driver_information = routes_page.wait_for_driver_information()


        assert routes_page.get_driver_rating() == "4,9"

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
