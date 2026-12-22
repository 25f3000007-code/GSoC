

profile = {
    "name": "Aditya Roy",
    "age": 20,
    "programming_languages": ["Python"],
}


def get_profile (dictionary, key):
    return dictionary[key]

print(get_profile(profile, "name"))
print(get_profile(profile, "age"))
print(get_profile(profile, "programming_languages"))



