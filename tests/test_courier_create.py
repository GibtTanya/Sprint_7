import requests
import pytest
from constants import courier_create_url

class TestCourierCreate:
    url = courier_create_url

    def test_courier_create_created(self, new_courier_data):
        res = requests.post(self.url, new_courier_data)
        assert res.status_code == 201 and res.json()['ok']

    def test_courier_create_duplicate_409(self, registered_courier_data):
        result = requests.post(self.url, data=registered_courier_data)
        assert result.status_code == 409 and result.json()['message'] == "Этот логин уже используется"


    @pytest.mark.parametrize('missing_field', ['login', 'password'])
    def test_courier_create_without_required_field_400(self, new_courier_data, missing_field ):
        new_courier_data.pop(missing_field)
        result = requests.post(self.url, data=new_courier_data)
        assert result.status_code == 400 and result.json()['message'] == "Недостаточно данных для создания учетной записи"

    
