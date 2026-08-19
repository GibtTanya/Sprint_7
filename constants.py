base_url = 'https://qa-scooter.praktikum-services.ru'
courier_create_url = f'{base_url}/api/v1/courier'
courier_login_url = f'{base_url}/api/v1/courier/login'
courier_delete_url = f'{base_url}/api/v1/courier/'
order_create_url = f'{base_url}/api/v1/orders'
order_get_list_url = f'{base_url}/api/v1/orders'

test_order_data = {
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