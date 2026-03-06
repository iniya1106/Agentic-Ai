travel_data = {
    "goa": [
        "Baga Beach",
        "Calangute Beach",
        "Fort Aguada",
        "Dudhsagar Waterfalls",
        "Anjuna Beach"
    ],

    "delhi": [
        "India Gate",
        "Red Fort",
        "Qutub Minar",
        "Lotus Temple",
        "Humayun's Tomb"
    ],

    "agra": [
        "Taj Mahal",
        "Agra Fort",
        "Mehtab Bagh",
        "Fatehpur Sikri",
        "Itmad-ud-Daulah"
    ],

    "jaipur": [
        "Amber Fort",
        "Hawa Mahal",
        "City Palace",
        "Jantar Mantar",
        "Nahargarh Fort"
    ],

    "mumbai": [
        "Gateway of India",
        "Marine Drive",
        "Elephanta Caves",
        "Juhu Beach",
        "Siddhivinayak Temple"
    ],

    "kerala": [
        "Munnar",
        "Alleppey Backwaters",
        "Wayanad",
        "Kovalam Beach",
        "Thekkady"
    ],

    "ooty": [
        "Ooty Lake",
        "Botanical Garden",
        "Doddabetta Peak",
        "Rose Garden",
        "Nilgiri Mountain Railway"
    ],

    "kodaikanal": [
        "Kodaikanal Lake",
        "Coaker's Walk",
        "Pillar Rocks",
        "Bryant Park",
        "Silver Cascade Falls"
    ],

    "varanasi": [
        "Kashi Vishwanath Temple",
        "Dashashwamedh Ghat",
        "Manikarnika Ghat",
        "Sarnath",
        "Assi Ghat"
    ],

    "ladakh": [
        "Pangong Lake",
        "Nubra Valley",
        "Magnetic Hill",
        "Leh Palace",
        "Shanti Stupa"
    ]
}


def get_places(city):
    city = city.lower()
    return travel_data.get(city, ["No travel data available"])