current_users = ['admin', 'alice', 'bob', 'charlie', 'perry', 'david', 'golaiath', 'jim', 'john']
current_users_lower = [user.lower() for user in current_users]
new_users = ['john', 'jane', 'jim', 'jill']

for new_user in new_users:
    if new_user.lower() in current_users_lower:
        print(f"Sorry, {new_user}, that username is already taken.")
    else:
        print(f"Great! {new_user} is available.")
