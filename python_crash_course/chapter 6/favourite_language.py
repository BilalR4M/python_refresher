favourite_language = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'ruby',
    'phil': 'python'
}

friends = ['phil', 'sarah']


for language in favourite_language.values(): 
    print(language.title())

# for name in favourite_language.keys():
#     print(f"Hi, {name.title()}")

#     if name in friends:
#         language = favourite_language[name].title()
#         print(f"{name.title()}, I see your favourite language is {language}!")