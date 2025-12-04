def map_to_district(latitude, longitude):
    # Dummy mapping for example – replace with your full list
    coord_map = {
        (11.14, 79.07): "Ariyalur",
        (12.70, 79.98): "Chengalpattu",
        (13.08, 80.27): "Chennai",
        (11.01, 76.96): "Coimbatore",
        (11.75, 79.75): "Cuddalore",
        (11.30, 77.90): "Dharmapuri",
        (11.45, 78.65): "Dindigul",
        (10.76, 78.08): "Erode",
        (10.62, 78.72): "Kallakurichi",
        (10.95, 78.08): "Kancheepuram",
        (9.73, 78.83): "Kanyakumari",
        (11.58, 78.05): "Karur",
        (11.48, 76.98): "Krishnagiri",
        (10.10, 78.79): "Madurai",
        (11.33, 77.72): "Mayiladuthurai",
        (11.02, 79.85): "Nagapattinam",
        (10.77, 79.83): "Namakkal",
        (10.75, 79.07): "Nilgiris",
        (9.97, 78.17): "Perambalur",
        (10.20, 77.48): "Pudukkottai",
        (11.22, 78.18): "Ramanathapuram",
        (9.38, 78.83): "Ranipet",
        (11.66, 78.16): "Salem",
        (10.73, 78.08): "Sivaganga",
        (12.58, 78.83): "Tenkasi",
        (10.77, 79.13): "Thanjavur",
        (8.88, 77.85): "Theni",
        (10.78, 79.15): "Thoothukudi",
        (11.10, 79.30): "Tiruchirappalli",
        (10.53, 77.82): "Tirunelveli",
        (11.82, 79.03): "Tirupathur",
        (11.11, 78.70): "Tiruppur",
        (12.50, 78.70): "Tiruvallur",
        (12.90, 79.13): "Tiruvannamalai",
        (10.76, 78.70): "Tiruvarur",
        (12.12, 78.57): "Vellore",
        (9.63, 77.95): "Viluppuram",
        (12.92, 79.13): "Virudhunagar"
    }

    # Round coordinates to match the keys exactly
    lat = round(latitude, 1)
    lon = round(longitude, 1)

    return coord_map.get((lat, lon), "Unknown")
