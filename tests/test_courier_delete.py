from constants import base_url
import requests

class TestCourierDelete:
    url = f'{base_url}/api/v1/courier/'

    def test_courier_delete_success(self, courier_id):
        urlWithId = f'{self.url}/{courier_id}'
        result = requests.delete(urlWithId)
        assert result.status_code == 200 and result.json()['ok']

    def test_courier_delete_without_id_400(self):
        result = requests.delete(self.url)
        assert result.status_code == 400 and result.json()['message'] == 'Недостаточно данных для удаления курьера'

    def test_courier_delete_wrong_id_404(self):
        url = f'{self.url}/100000'
        result = requests.delete(url)
        assert result.status_code == 404 and result.json()['message'] == 'Курьера с таким id нет'