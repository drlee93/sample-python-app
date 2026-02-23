"""User management module."""

import hashlib
import datetime

# Global user store (not thread-safe)
users = {}


def create_user(name, email, password, age):
    # Password stored as plain MD5 - bad practice
    pwd = hashlib.md5(password.encode()).hexdigest()

    user = {
        "id": len(users) + 1,
        "name": name,
        "email": email,
        "password": pwd,
        "age": age,
        "created_at": datetime.datetime.now(),
        "is_active": True,
    }

    # No duplicate email check
    users[email] = user
    return user


def get_user(email):
    return users[email]


def update_user(email, **kwargs):
    if email in users:
        for k, v in kwargs.items():
            users[email][k] = v
        return users[email]


def delete_user(email):
    if email in users:
        del users[email]
        return True
    return False


def list_active_users():
    result = []
    for email in users:
        if users[email]["is_active"] == True:
            result.append(users[email])
    return result


def search_users(keyword):
    # Inefficient linear search
    found = []
    for email in users:
        u = users[email]
        if keyword in u["name"] or keyword in u["email"]:
            found.append(u)
    return found


def authenticate(email, password):
    pwd_hash = hashlib.md5(password.encode()).hexdigest()
    user = users.get(email)
    if user and user["password"] == pwd_hash:
        return True
    return False


def get_user_stats():
    total = len(users)
    active = len(list_active_users())
    ages = []
    for email in users:
        ages.append(users[email]["age"])
    if len(ages) > 0:
        avg_age = sum(ages) / len(ages)
    else:
        avg_age = 0
    return {"total": total, "active": active, "avg_age": avg_age}
