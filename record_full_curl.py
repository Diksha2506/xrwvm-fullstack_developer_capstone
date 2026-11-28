import urllib.request
import json
import os

os.makedirs('capstone/evidence', exist_ok=True)

# Task 8: getdealerreviews
resp = urllib.request.urlopen('http://127.0.0.1:8000/djangoapp/reviews/dealer/1')
rev_json = resp.read().decode()
with open('capstone/evidence/getdealerreviews', 'w') as f:
    f.write('curl -X GET http://localhost:8000/djangoapp/reviews/dealer/1\n' + rev_json + '\n')
print('getdealerreviews written (full JSON)')

# Task 9: getalldealers
resp = urllib.request.urlopen('http://127.0.0.1:8000/djangoapp/get_dealers')
dealers_json = resp.read().decode()
with open('capstone/evidence/getalldealers', 'w') as f:
    f.write('curl -X GET http://localhost:8000/djangoapp/get_dealers\n' + dealers_json + '\n')
print('getalldealers written (full JSON)')

# Task 10: getdealerbyid
resp = urllib.request.urlopen('http://127.0.0.1:8000/djangoapp/dealer/1')
dealer_json = resp.read().decode()
with open('capstone/evidence/getdealerbyid', 'w') as f:
    f.write('curl -X GET http://localhost:8000/djangoapp/dealer/1\n' + dealer_json + '\n')
print('getdealerbyid written (full JSON)')

# Task 11: getdealersbyState
resp = urllib.request.urlopen('http://127.0.0.1:8000/djangoapp/get_dealers/Kansas')
kansas_json = resp.read().decode()
with open('capstone/evidence/getdealersbyState', 'w') as f:
    f.write('curl -X GET http://localhost:8000/djangoapp/get_dealers/Kansas\n' + kansas_json + '\n')
print('getdealersbyState written (full JSON)')

# Tasks 14-15: getallcarmakes
resp = urllib.request.urlopen('http://127.0.0.1:8000/djangoapp/get_cars')
cars_json = resp.read().decode()
with open('capstone/evidence/getallcarmakes', 'w') as f:
    f.write('curl -X GET http://localhost:8000/djangoapp/get_cars\n' + cars_json + '\n')
print('getallcarmakes written (full JSON)')
