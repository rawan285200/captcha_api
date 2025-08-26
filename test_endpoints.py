import requests
import base64

API_KEY = "testkey123"
URL = "http://127.0.0.1:8000"

# ====== تجربة solve.php ======
with open("app/workers/626350.jpg", "rb") as f:
    img_base64 = base64.b64encode(f.read()).decode()

data_solve = {
    "key": API_KEY,
    "method": "base64",
    "body": img_base64
}

r_solve = requests.post(f"{URL}/solve.php", data=data_solve)
print("solve.php response:", r_solve.text)


# ====== تجربة In_php ======
data_in = {
    "key": API_KEY,
    "method": "base64",
    "body": img_base64
}

r_in = requests.post(f"{URL}/In_php", data=data_in)
print("In_php response:", r_in.text)
task_id = r_in.text.split("|")[1]  # ناخد الـ task_id

# ====== تجربة res.php ======
params_res = {
    "key": API_KEY,
    "id": task_id
}

r_res = requests.get(f"{URL}/res.php", params=params_res)
print("res.php response:", r_res.text)

# ====== تجربة رصيد ======
params_balance = {
    "key": API_KEY,
    "action": "getbalance"
}

r_balance = requests.get(f"{URL}/res.php", params=params_balance)
print("Balance:", r_balance.text)