def side_effects(cities):
    print(cities)
    cities += [" Birmingham", " Braford"]
    print(cities)

locations = [" London", "Leeds", "Glasgow", "Sheffield"]
side_effects(locations)
print(locations)
