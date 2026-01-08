import curl_cffi.requests as requests_c
import requests
import time

cookie = ''

def accid_from_cookie(cookie):
    url = "https://users.roblox.com/v1/users/authenticated"
    headers = {
        "cookie": f".ROBLOSECURITY={cookie}"
    }
    response = requests.get(url, headers=headers)
    return response.json().get("id")

def crsf(cookie):
    url = "https://auth.roblox.com/v2/logout"
    headers = {
        "cookie": f".ROBLOSECURITY={cookie}"
    }
    response = requests.post(url, headers=headers)
    return response.headers.get("x-csrf-token")

def unfollow(cookie, token, userid):
    url = f"https://friends.roblox.com/v1/users/{userid}/unfollow"
    headers = {
        "x-csrf-token": token,
        "cookie": f".ROBLOSECURITY={cookie}"
    }
    response = requests_c.post(url, headers=headers, impersonate="chrome120")
    return response.status_code

def leave_group(cookie, token, group_id, accid):
    url = f"https://groups.roblox.com/v1/groups/{group_id}/users/{accid}"
    headers = {
        "x-csrf-token": token,
        "cookie": f".ROBLOSECURITY={cookie}"
    }
    response = requests_c.delete(url, headers=headers, impersonate="chrome120")
    return response.status_code

if __name__ == "__main__":
    choice = int(input("unfollow or leave group (1/2): "))
    if choice == 1:
        user_id = input("user id to unfollow: ")
        token = crsf(cookie)
        status = unfollow(cookie, token, user_id)
        print(f"status code: {status}")
    elif choice == 2:
        group_id = input("group id to leave: ")
        token = crsf(cookie)
        accid = accid_from_cookie(cookie)
        status = leave_group(cookie, token, group_id, accid)
        print(f"status code: {status}")
    else:
        print("nga 🥀")
