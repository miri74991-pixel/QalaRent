def estimate_monthly_rent(
    district, rooms, area, year, building_class, renovation,
    furnished, near_transport, near_school, near_healthcare
):
    """
    Transparent illustrative formula for the early QalaRent prototype.
    Not trained on market data and not suitable for real pricing decisions.
    """
    district_factor = {
        "Yesil": 1.18,
        "Almaty": 0.98,
        "Saryarka": 0.92,
        "Baikonyr": 0.94,
        "Nura": 1.12,
        "Other / Not sure": 1.00,
    }[district]

    class_factor = {
        "Economy": 0.90,
        "Comfort": 1.00,
        "Business": 1.15,
        "Premium": 1.30,
    }[building_class]

    renovation_factor = {
        "Basic": 0.92,
        "Good": 1.00,
        "Designer": 1.12,
    }[renovation]

    if year < 2000:
        age_factor = 0.90
    elif year < 2015:
        age_factor = 0.96
    elif year < 2022:
        age_factor = 1.00
    else:
        age_factor = 1.06

    # Fictional starting assumptions used only to demonstrate application logic.
    base = 3000 * area + max(rooms - 1, 0) * 12000
    amenities_factor = 1.0
    amenities_factor += 0.025 if near_transport else 0
    amenities_factor += 0.015 if near_school else 0
    amenities_factor += 0.010 if near_healthcare else 0
    furniture_factor = 1.04 if furnished else 1.0

    estimate = (
        base * district_factor * class_factor * renovation_factor
        * age_factor * amenities_factor * furniture_factor
    )
    estimate = round(estimate / 1000) * 1000
    low = round(estimate * 0.90 / 1000) * 1000
    high = round(estimate * 1.10 / 1000) * 1000

    explanation = (
        f"District: {district}; rooms: {rooms}; area: {area} m²; "
        f"building year: {year}; building class: {building_class}; "
        f"renovation: {renovation}; furnished: {'yes' if furnished else 'no'}. "
        "Nearby amenities are represented by small illustrative adjustments."
    )
    return int(estimate), int(low), int(high), explanation
