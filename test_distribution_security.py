from rest_framework.test import APIClient
from django.contrib.auth import get_user_model

User = get_user_model()
client = APIClient()
client.defaults['HTTP_HOST'] = 'localhost'

response = client.get('/api/distributions/')
print('Anonymous distribution access:', response.status_code)

farmer = User.objects.get(username='farmer001')
client.force_authenticate(user=farmer)
response = client.get('/api/distributions/')
print('Farmer distribution access:', response.status_code)

response = client.get('/api/orders/')
print('Farmer orders access:', response.status_code)
