def user_profile(first_name, last_name, **user_info):
    """Build a dictionary containing everything we know about a user"""

    user_info['first_name'] = first_name
    user_info['last_name'] = last_name

    return user_info

bilal = user_profile('Bilal', 'Awshid', occupation='Software Engineer', age='25', field='AI integration') 
print(bilal)