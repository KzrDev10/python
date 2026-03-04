travel_log = [
{
    "country": "France",
    "visits": 12,
    "cities": ["Paris", "Lille", "Dijon"]
},

{
    "country": "Germany",
    "visits": 5,
    "cities": ["Berlin", "Hamburg", "Stuttgart"]
}

]

def add_new_country(n_country, n_visits, n_cities):
    new_country = {}
    new_country["country"] = n_country
    new_country["visits"] = n_visits
    new_country["cities"] = n_cities
    travel_log.append(new_country)
    

add_new_country("Russia", 2, ["Moscow", "Saint Petersburg"])
print(travel_log)