cities =["bhopal","banka","pune","delhi","jaipur","chennai","mumbai","indore"]
print("First 4 cities:",cities[:4])
print("Last 4 cities:",cities[-4:])

cities.append("hyderabad")
print(cities)
cities.remove("bhopal")
print(cities)

tuple = tuple(cities)
print(tuple)