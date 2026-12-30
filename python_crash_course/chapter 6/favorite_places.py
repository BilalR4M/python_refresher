favorite_places = {
    'jane':['Canada', 'Texas', 'Kandy'],
    'tara':['Malibu', 'Ibiza', 'Thailand'],
    'peter':['Shan-hai', 'Kalampur', 'Melbourne']
}

for name, places in favorite_places.items():
    print(f'{name.title()} likes {', '.join(place.title() for place in places)}')