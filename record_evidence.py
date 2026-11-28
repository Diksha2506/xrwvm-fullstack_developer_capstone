import urllib.request
import json
import os

os.makedirs('capstone/evidence', exist_ok=True)

# 5. loginuser
login_data = json.dumps({'userName': 'admin', 'password': 'adminpassword'}).encode('utf-8')
req = urllib.request.Request('http://127.0.0.1:8000/djangoapp/login', data=login_data, headers={'Content-Type': 'application/json'})
resp = urllib.request.urlopen(req)
login_out = resp.read().decode()
with open('capstone/evidence/loginuser', 'w') as f:
    f.write('curl -X POST http://localhost:8000/djangoapp/login \\\n  -H "Content-Type: application/json" \\\n  -d \'{"userName": "admin", "password": "adminpassword"}\'\n\n' + login_out + '\n')
print('loginuser saved')

# 6. logoutuser
resp = urllib.request.urlopen('http://127.0.0.1:8000/djangoapp/logout')
logout_out = resp.read().decode()
with open('capstone/evidence/logoutuser', 'w') as f:
    f.write('curl -X GET http://localhost:8000/djangoapp/logout\n\n' + logout_out + '\n')
print('logoutuser saved')

# 8. getdealerreviews
resp = urllib.request.urlopen('http://127.0.0.1:8000/djangoapp/reviews/dealer/1')
rev_out = resp.read().decode()
with open('capstone/evidence/getdealerreviews', 'w') as f:
    f.write('curl -X GET http://localhost:8000/djangoapp/reviews/dealer/1\n\n' + rev_out + '\n')
print('getdealerreviews saved')

# 9. getalldealers
resp = urllib.request.urlopen('http://127.0.0.1:8000/djangoapp/get_dealers')
dealers_out = resp.read().decode()
with open('capstone/evidence/getalldealers', 'w') as f:
    f.write('curl -X GET http://localhost:8000/djangoapp/get_dealers\n\n' + dealers_out + '\n')
print('getalldealers saved')

# 10. getdealerbyid
resp = urllib.request.urlopen('http://127.0.0.1:8000/djangoapp/dealer/1')
dealer_out = resp.read().decode()
with open('capstone/evidence/getdealerbyid', 'w') as f:
    f.write('curl -X GET http://localhost:8000/djangoapp/dealer/1\n\n' + dealer_out + '\n')
print('getdealerbyid saved')

# 11. getdealersbyState
resp = urllib.request.urlopen('http://127.0.0.1:8000/djangoapp/get_dealers/Kansas')
kansas_out = resp.read().decode()
with open('capstone/evidence/getdealersbyState', 'w') as f:
    f.write('curl -X GET http://localhost:8000/djangoapp/get_dealers/Kansas\n\n' + kansas_out + '\n')
print('getdealersbyState saved')

# 14-15. getallcarmakes
resp = urllib.request.urlopen('http://127.0.0.1:8000/djangoapp/get_cars')
cars_out = resp.read().decode()
with open('capstone/evidence/getallcarmakes', 'w') as f:
    f.write('curl -X GET http://localhost:8000/djangoapp/get_cars\n\n' + cars_out + '\n')
print('getallcarmakes saved')

# 16. analyzereview
resp = urllib.request.urlopen('http://127.0.0.1:5050/analyze/Fantastic%20services')
analysis_out = resp.read().decode()
with open('capstone/evidence/analyzereview', 'w') as f:
    f.write('curl -X GET "http://localhost:5050/analyze/Fantastic services"\n\n' + analysis_out + '\n')
print('analyzereview saved')
