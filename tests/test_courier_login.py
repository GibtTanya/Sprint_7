from constants import courier_login_url
import requests
import pytest
import allure

class TestCourierLogin:
    @allure.title('Проверка успешной авторизации')
    def test_courier_login_success(self, login_courier_data):
        result = requests.post(courier_login_url, data=login_courier_data)
        assert result.status_code == 200 and result.json()['id']

        
    @allure.title('Проверка ошибки при авторизации без обязательного поля login/password')
    @pytest.mark.parametrize('missing_field', ['login', 'password'])
    def test_courier_login_without_required_field_400(self,login_courier_data, missing_field ):
        login_courier_data.pop(missing_field)
        result = requests.post(courier_login_url, data=login_courier_data)
        assert result.status_code == 400 and result.json()['message'] == 'Недостаточно данных для входа'


    @allure.title('Проверка ошибки при авторизации с неверными данными ')
    @pytest.mark.parametrize('field, value', [['login', 'test'],['password', 'test']])
    def test_courier_login_wrong_cred_404(self, login_courier_data, field, value):
        login_courier_data[field]=value 
        result = requests.post(courier_login_url, data=login_courier_data)
        assert result.status_code == 404 and result.json()['message'] == 'Учетная запись не найдена'
    