from constants import order_create_url, test_order_data
import pytest
import requests
import json
import allure

class TestOrdersCreate:
    @allure.title('Проверка успешного создания заказа')
    @pytest.mark.parametrize('color', [["BLACK"], ["GREY"], ["BLACK","GREY"], [] ])
    def test_order_create_can_use_one_color_success(self,new_order_data, color):
        new_order_data['color'] = color
        result = requests.post(order_create_url, data=json.dumps(test_order_data))
        assert result.status_code == 201 and result.json()['track']
    