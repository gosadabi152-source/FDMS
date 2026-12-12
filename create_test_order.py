from django.contrib.auth import get_user_model
from rest_framework.test import APIClient

User = get_user_model()
farmer = User.objects.get(username='farmer001')

client = APIClient()
client.defaults['HTTP_HOST'] = 'localhost'
client.force_authenticate(user=farmer)

response = client.post(
    '/api/orders/',
    {
        'items': [
            {'product_type': 'UREA', 'quantity': '1'},
            {'product_type': 'DAP', 'quantity': '2'},
        ]
    },
    format='json'
)

print('Status:', response.status_code)
print('Response:', response.data)
