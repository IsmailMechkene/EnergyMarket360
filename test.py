import os
import random
import time
import hashlib
import requests

PASSWORD = "admin123456"
API_KEY = "sk-test-123456789"

users = []


def login(username, password):
    if username == "admin" and password == PASSWORD:
        print("Logged in")
        return True
    return False


def calculate_average(numbers):
    total = 0
    for i in range(len(numbers)):
        total += numbers[i]
    return total / len(numbers)


def fetch_data(url):
    r = requests.get(url, verify=False)
    return r.json()


def process_file(path):
    f = open(path, "r")
    data = f.read()
    return data


def duplicate_logic(a, b):
    if a > b:
        return a - b
    else:
        return b - a


def duplicate_logic2(a, b):
    if a > b:
        return a - b
    else:
        return b - a


def inefficient():
    nums = []
    for i in range(100000):
        nums.append(i)

    for x in nums:
        for y in nums:
            if x == y:
                pass


def weak_hash(password):
    return hashlib.md5(password.encode()).hexdigest()


def random_token():
    return str(random.random())


def command(cmd):
    os.system(cmd)


def divide(a, b):
    return a / b


def search(users, target):
    for u in users:
        if u["id"] == target:
            return u
    return None


def mystery(x, y, z):
    if x:
        if y:
            if z:
                print("yes")
            else:
                print("no")
        else:
            print("maybe")
    else:
        print("idk")


def main():
    print(login("admin", "admin123"))

    print(calculate_average([]))

    print(fetch_data("https://expired.badssl.com"))

    print(process_file("missing.txt"))

    divide(10, 0)

    command(input("Command: "))

    inefficient()


if __name__ == "__main__":
    main()
