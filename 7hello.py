cities= {
    "New york": 8000000,
    "Los Angeles": 4000000,
    "chicago": 2700000,
    "houston" : 2300000
}
print(type(cities))
cities["bengaluru"]= 12000000
print(cities)
cities["bengaluru"]= 1000000
print(cities)
cities.pop("houston")
print(cities)
print(cities.keys())
print(cities.values())

#nested dictionary practice
friends = {
    "friend1": {
        "name": "Rahul",
        "favorite_subject": "Maths",
        "favorite_food": "Pizza"
    },
    "friend2": {
        "name": "Anjali",
        "favorite_subject": "Science",
        "favorite_food": "Pani Puri"
    }
}
print(friends["friend1"]["favorite_food"])
print(friends["friend2"]["favorite_subject"])

print(cities.get("chicago", "city not found"))
print(cities.items())


