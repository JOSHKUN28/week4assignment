def courier_price(weight_kg, destination, is_fragile=False, insurance_value=0):
    total = 0
    charge = insurance_value * 0.015
    if destination == "local":
        base_fee = 8000
        per_kg_rate = 1500
        if weight_kg <= 1:
            total = base_fee + charge
        elif 1 < weight_kg <= 5:
            total = base_fee + (weight_kg - 1) * per_kg_rate + charge
        elif weight_kg > 5:
            extra_kg = weight_kg - 5
            if extra_kg <= 4:
                total = base_fee + (extra_kg * per_kg_rate) + charge
            else:
                weight_charge = (4 * per_kg_rate) + ((extra_kg - 4) * per_kg_rate * 0.8)
                total = base_fee + weight_charge + charge
        if is_fragile:
            total += 12000
        return round(total)
    elif destination == "regional":
        base_fee = 15000
        per_kg_rate = 2500
        if weight_kg <= 1:
            total = base_fee + charge
        elif 1 < weight_kg <= 5:
            total = base_fee + (weight_kg - 1) * per_kg_rate + charge
        elif weight_kg > 5:
            extra_kg = weight_kg - 5
            if extra_kg <= 4:
                total = base_fee + (extra_kg * per_kg_rate) + charge
            else:
                weight_charge = (4 * per_kg_rate) + ((extra_kg - 4) * per_kg_rate * 0.8)
                total = base_fee + weight_charge + charge
        if is_fragile:
            total += 12000
        return round(total)
    elif destination == "international":
        base_fee = 35000
        per_kg_rate = 4500
        if weight_kg <= 1:
            total = base_fee + charge
        elif 1 < weight_kg <= 5:
            total = base_fee + (weight_kg - 1) * per_kg_rate + charge
        elif weight_kg > 5:
            extra_kg = weight_kg - 5
            if extra_kg <= 4:
                total = base_fee + (extra_kg * per_kg_rate) + charge
            else:
                weight_charge = (4 * per_kg_rate) + ((extra_kg - 4) * per_kg_rate * 0.8)
                total = base_fee + weight_charge + charge
        if is_fragile:
            total += 12000
        return round(total)

print(courier_price(0.5, "local"))
print(courier_price(3, "regional"))
print(courier_price(7, "local", is_fragile=True))
print(courier_price(2, "international", insurance_value=500000))