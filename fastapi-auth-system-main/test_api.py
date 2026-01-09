import requests

BASE_URL = "http://127.0.0.1:8000"

def register():
    r = requests.post(
        f"{BASE_URL}/register",
        json={
            "username": "Krish",
            "email": "krish@gmail.com",
            "password": "1234"
        }
    )
    print("Register:", r.json())

def login():
    r = requests.post(
        f"{BASE_URL}/login",
        json={
            "email": "krish@gmail.com",
            "password": "1234"
        }
    )
    print("Login:", r.json())

def forgot_password():
    r = requests.post(
        f"{BASE_URL}/forgot-password",
        json={
            "email": "krish@gmail.com",
            "new_password": "abcd"
        }
    )
    print("Forgot Password:", r.json())

def change_password():
    r = requests.post(
        f"{BASE_URL}/change-password",
        json={
            "email": "krish@gmail.com",
            "old_password": "abcd",
            "new_password": "9999"
        }
    )
    print("Change Password:", r.json())

if __name__ == "__main__":
    register()
    login()
    forgot_password()
    change_password()
