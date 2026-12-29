def get_user_email(users, user_id):
    user = users.get(user_id)
    if not user or not user["email"]:
        return None
    return user["email"].lower()

user_database = {
    101: {"name": "Alice", "email": "ALICE@EXAMPLE.COM"},
    102: {"name": "Bob", "email": "BOB@EXAMPLE.COM"},
    103: {"name": "Charlie", "email": None}
}

print(get_user_email(user_database, 101))
print(get_user_email(user_database, 103))
print(get_user_email(user_database, 104))
print(get_user_email(user_database, 102))
print("Total users:", len(user_database))
print("User 101 name:", user_database[101]["name"])
print("User 102 name:", user_database[102]["name"])
print("User 103 name:", user_database[103]["name"])
