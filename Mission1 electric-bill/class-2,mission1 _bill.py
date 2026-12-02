def electricity_bill():
    # ইউজার ইনপুট নেওয়া
    name = input("গ্রাহকের নাম লিখুন: ")
    units = float(input("মোট ইউনিট লিখুন: "))

    # মাইনাস ইউনিট চেক
    if units < 0:
        print("ইউনিট মাইনাস হতে পারে না")
        return

    # ধাপে ধাপে বিদ্যুৎ খরচ হিসাব
    energy_cost = 0
    breakdown = []  # বোনাস: প্রতিটা ধাপের হিসাব রাখার জন্য

    if units <= 75:
        cost = units * 5
        energy_cost = cost
        breakdown.append(f"১–৭৫ ইউনিট: {units:g} × 5 = ৳{cost:.2f}")
    elif units <= 200:
        cost1 = 75 * 5
        cost2 = (units - 75) * 7
        energy_cost = cost1 + cost2
        breakdown.append(f"১–৭৫ ইউনিট: 75 × 5 = ৳{cost1:.2f}")
        breakdown.append(f"৭৬–{units:g} ইউনিট: {units - 75:g} × 7 = ৳{cost2:.2f}")
    elif units <= 300:
        cost1 = 75 * 5
        cost2 = (200 - 75) * 7
        cost3 = (units - 200) * 8
        energy_cost = cost1 + cost2 + cost3
        breakdown.append(f"১–৭৫ ইউনিট: 75 × 5 = ৳{cost1:.2f}")
        breakdown.append(f"৭৬–২০০ ইউনিট: 125 × 7 = ৳{cost2:.2f}")
        breakdown.append(f"২০১–{units:g} ইউনিট: {units - 200:g} × 8 = ৳{cost3:.2f}")
    else:
        cost1 = 75 * 5
        cost2 = (200 - 75) * 7
        cost3 = (300 - 200) * 8
        cost4 = (units - 300) * 10
        energy_cost = cost1 + cost2 + cost3 + cost4
        breakdown.append(f"১–৭৫ ইউনিট: 75 × 5 = ৳{cost1:.2f}")
        breakdown.append(f"৭৬–২০০ ইউনিট: 125 × 7 = ৳{cost2:.2f}")
        breakdown.append(f"২০১–৩০০ ইউনিট: 100 × 8 = ৳{cost3:.2f}")
        breakdown.append(f"৩০০+ ইউনিট: {units - 300:g} × 10 = ৳{cost4:.2f}")

    # ডিমান্ড চার্জ ও VAT
    demand_charge = 50
    vat = (energy_cost + demand_charge) * 0.05
    total = energy_cost + demand_charge + vat

    # রসিদ প্রিন্ট
    print("\n" + "=" * 35)
    print("       ⚡ বিদ্যুৎ বিল রসিদ ⚡")
    print("=" * 35)
    print(f"গ্রাহকের নাম : {name}")
    print(f"মোট ইউনিট   : {units:g}")
    print("-" * 35)
    print("ধাপে ধাপে হিসাব:")
    for line in breakdown:
        print("  " + line)
    print("-" * 35)
    print(f"বিদ্যুৎ খরচ   : ৳{energy_cost:.2f}")
    print(f"ডিমান্ড চার্জ : ৳{demand_charge:.2f}")
    print(f"VAT (৫%)     : ৳{vat:.2f}")
    print("-" * 35)
    print(f"মোট বিল      : ৳{total:.2f}")
    print("=" * 35)


# প্রোগ্রাম চালানো
if __name__ == "__main__":
    electricity_bill()