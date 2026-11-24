users = [
    {"name": "Alice", "role": "admin"},
    {"name": "Bob", "role": "user"},
    {"name": "Charlie", "role": "admin"},
    {"name": "David"},
    {"name": "Eve", "role": "moderator"}
]

for i in range(len(users)):
    try:
        if users[i]['role'] == 'role':
            print(users[i]['role'])
        else:
            print ('no admin found') 
    except KeyError:
        continue

""" for user in users:
    try:
        if user['role'] == 'admin':
            print(user['name'])
    except KeyError:
        continue """