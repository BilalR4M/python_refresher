cities = {
     'perth':'australia',
     'chennai':'india',
     'sri lanka':'colombo'   
}

def city_country(city, country):
    return f"{city.title()}, {country.title()}"

for city, country in cities.items():
    print(city_country(city,country))


    



