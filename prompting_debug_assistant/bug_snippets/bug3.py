def get_user_email(users, user_id):
    user = users[user_id]
    return user["email"].lower()

user_database = {
    101: {"name": "Alice", "email": "ALICE@EXAMPLE.COM"},
    102: {"name": "Bob", "email": "BOB@EXAMPLE.COM"},
    103: {"name": "Charlie", "email": None}
}

print(get_user_email(user_database, 101))
print(get_user_email(user_database, 103))
print(get_user_email(user_database, 104))