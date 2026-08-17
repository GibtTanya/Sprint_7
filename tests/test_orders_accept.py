from constants import base_url
import requests

class TestOrdersAccept:
    def generateUrl(self, id):
        return f'{base_url}/api/v1/orders/accept/{id}'
    def test_orders_accept_success(self, courier_id, order_id):
        result = requests.put(f'{base_url}/api/v1/orders/accept/{order_id}?courierId={courier_id}')
        assert result.status_code == 200 and result.json()['ok']

    def test_orders_accept_without_order_id_400(self, courier_id):
        result = requests.put(f'{base_url}/api/v1/orders/accept/?courierId={courier_id}')
        assert result.status_code == 400 and result.json()['message'] == 'Недостаточно данных для поиска'

    def test_orders_accept_with_wrong_num_404(self, courier_id):
        testOrderId = 1000000
        result = requests.put(f'{base_url}/api/v1/orders/accept/{testOrderId}?courierId={courier_id}')
        assert result.status_code == 404 and result.json()['message'] == 'Заказа с таким id не существует'

    def test_orders_accept_without_courier_id_400(self, order_id):
        result = requests.put(f'{base_url}/api/v1/orders/accept/{order_id}')
        assert result.status_code == 400 and result.json()['message'] == 'Недостаточно данных для поиска'

    def test_orders_accept_with_wrong_courier_id_404(self, order_id):
        testCourierId = 1000000
        result = requests.put(f'{base_url}/api/v1/orders/accept/{order_id}?courierId={testCourierId}')
        assert result.status_code == 404 and result.json()['message'] == 'Курьера с таким id не существует'