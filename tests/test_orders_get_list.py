from constants import order_get_list_url
import requests
class TestOrdersGetList:
    def test_orders_get_list_correct_response_data(self):
        request = requests.get(order_get_list_url)
        assert request.status_code == 200 and request.json()['orders']