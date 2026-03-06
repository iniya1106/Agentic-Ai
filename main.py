from travel_data import get_places

print("🌍 Travel Agent")
print("Type a city name to see places")
print("Type 'exit' to quit\n")

while True:

    city = input("Enter city: ").lower()

    # exit condition
    if city == "exit":
        print("Thank you for using Travel Agent 👋")
        break

    places = get_places(city)

    print("\nPlaces to visit:")
    for place in places:
        print("-", place)

    print()