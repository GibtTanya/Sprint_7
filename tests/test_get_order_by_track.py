import requests
import allure
from constants import base_url

class TestGetOrderByTrack:
    @allure.title('Проверка успешного получения заказа по трек номеру')
    def test_get_order_by_track(self, order_track):
        res = requests.get(f'{base_url}/api/v1/orders/track?t={order_track}')
        assert res.status_code == 200 and res.json()['order']

    @allure.title('Проверка ошибки при получении заказа без указания трек номера')
    def test_get_order_by_track_without_track_400(self):
        res = requests.get(f'{base_url}/api/v1/orders/track')
        assert res.status_code == 400 and res.json()['message'] == 'Недостаточно данных для поиска'

    @allure.title('Проверка ошибки при получении заказа по неверному трек номеру')
    def test_get_order_by_track_with_wrong_track_404(self):
        testTrackId = 100000
        res = requests.get(f'{base_url}/api/v1/orders/track?t={testTrackId}')
        assert res.status_code == 404 and res.json()['message'] == 'Заказ не найден'