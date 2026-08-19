from constants import base_url
import requests
import allure

class TestOrdersAccept:
    def generateUrl(self, id):
        return f'{base_url}/api/v1/orders/accept/{id}'
    
    @allure.title('Проверка успешного принятия заказа курьером')
    def test_orders_accept_success(self, courier_id, order_id):
        result = requests.put(f'{base_url}/api/v1/orders/accept/{order_id}?courierId={courier_id}')
        assert result.status_code == 200 and result.json()['ok']

    @allure.title('Проверка ошибки принятия заказа курьером без указания айди заказа')
    def test_orders_accept_without_order_id_400(self, courier_id):
        result = requests.put(f'{base_url}/api/v1/orders/accept/?courierId={courier_id}')
        assert result.status_code == 400 and result.json()['message'] == 'Недостаточно данных для поиска'

    @allure.title('Проверка ошибки принятия заказа курьером при указании неверного айди заказа')
    def test_orders_accept_with_wrong_num_404(self, courier_id):
        testOrderId = 1000000
        result = requests.put(f'{base_url}/api/v1/orders/accept/{testOrderId}?courierId={courier_id}')
        assert result.status_code == 404 and result.json()['message'] == 'Заказа с таким id не существует'

    @allure.title('Проверка ошибки принятия заказа курьером без указания айди курьера')
    def test_orders_accept_without_courier_id_400(self, order_id):
        result = requests.put(f'{base_url}/api/v1/orders/accept/{order_id}')
        assert result.status_code == 400 and result.json()['message'] == 'Недостаточно данных для поиска'

    @allure.title('Проверка ошибки принятия заказа курьером при указании неверного айди курьера')
    def test_orders_accept_with_wrong_courier_id_404(self, order_id):
        testCourierId = 1000000
        result = requests.put(f'{base_url}/api/v1/orders/accept/{order_id}?courierId={testCourierId}')
        assert result.status_code == 404 and result.json()['message'] == 'Курьера с таким id не существует'