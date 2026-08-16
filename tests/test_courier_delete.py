from constants import base_url, courier_login_url
import requests

class TestCourierDelete:
    def generateUrl(self, id=None):
        if(id):
            return f'{base_url}/api/v1/courier/{id}'
        else:
            return f'{base_url}/api/v1/courier'
        
    def test_courier_delete_success(self, courier_id):
        result = requests.delete(self.generateUrl(courier_id))
        assert result.status_code == 200 and result.json()['ok']

    def test_courier_delete_without_id_400(self):
        result = requests.delete(self.generateUrl())
        assert result.status_code == 400 and result.json()['message']

    def test_courier_delete_wrong_id_404(self):
        result = requests.delete(self.generateUrl(100000))
        assert result.status_code == 404 and result.json()['message']