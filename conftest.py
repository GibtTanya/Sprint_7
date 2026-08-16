import pytest
from helpers import register_new_courier_and_return_login_password, generate_random_string
import requests
from constants import courier_create_url, courier_login_url, order_create_url, base_url
import json

@pytest.fixture
def new_courier_data():
    return {
        'login': generate_random_string(10),
        'password': generate_random_string(10),
        'first_name': generate_random_string(10),
    }   

@pytest.fixture
def registered_courier_data(new_courier_data):
    res = requests.post(courier_create_url, new_courier_data)
    yield(new_courier_data)
    

@pytest.fixture
def login_courier_data(registered_courier_data):
    registered_courier_data.pop('first_name')
    return registered_courier_data

@pytest.fixture
def courier_id(registered_courier_data):
    registered_courier_data.pop('first_name')
    response = requests.post(courier_login_url, registered_courier_data)
    yield(response.json()['id'])
    requests.delete(f'{base_url}/api/v1/courier/{response.json()['id']}')


@pytest.fixture
def new_order_data():
    return {
        "firstName": "Naruto",
        "lastName": "Uchiha",
        "address": "Konoha, 142 apt.",
        "metroStation": 4,
        "phone": "+7 800 355 35 35",
        "rentTime": 5,
        "deliveryDate": "2020-06-06",
        "comment": "Saske, come back to Konoha",
        "color": []
    }

@pytest.fixture
def order_track(new_order_data):
    order_result = requests.post(order_create_url, data=json.dumps(new_order_data))
    return order_result.json()["track"]

@pytest.fixture
def order_id(new_order_data):
    order_result = requests.post(order_create_url, data=json.dumps(new_order_data))
    trackId = order_result.json()["track"]
    get_order_id_result = requests.get(f'{base_url}/api/v1/orders/track?t={trackId}')
    yield(get_order_id_result.json()["order"]["id"])
  