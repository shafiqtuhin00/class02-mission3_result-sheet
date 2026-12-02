def bus_ticket_counter():
    # ---- সেটআপ ----
    total_seats = 40
    seats_left = total_seats
    fare = 800

    student_discount = 0.20   # ২০%
    child_discount = 0.50     # ৫০%
    bulk_qty = 5              # ৫ বা তার বেশি টিকিটে ছাড়
    bulk_discount = 100       # ৳১০০

    sold_tickets = 0
    total_income = 0

    print("🚌 ঢাকা → চট্টগ্রাম বাস কাউন্টারে স্বাগতম!")
    print(f"মোট সিট: {total_seats} | ভাড়া: ৳{fare} প্রতি টিকিট\n")

    while True:
        # ---- হাউসফুল চেক ----
        if seats_left == 0:
            print("হাউসফুল! 🎉")
            print("=" * 40)

        # ---- মেনু ----
        print("\n" + "-" * 40)
        print("১. টিকিট কাটুন")
        print("২. বাকি সিট দেখুন")
        print("৩. আজকের হিসাব")
        print("৪. কাউন্টার বন্ধ করুন")
        print("-" * 40)
        choice = input("অপশন বেছে নিন: ").strip()

        # ===== অপশন ১: টিকিট =====
        if choice == "1":
            if seats_left == 0:
                print("দুঃখিত, আর কোনো সিট নেই।")
                continue

            # টিকিট সংখ্যা — বোনাস: abc / -2 হ্যান্ডেল
            while True:
                qty_str = input(f"কয়টা টিকিট? (সর্বোচ্চ {seats_left}) ").strip()
                if not qty_str.isdigit():
                    print("সঠিক সংখ্যা লিখুন (যেমন 3)।")
                    continue
                qty = int(qty_str)
                if qty <= 0:
                    print("টিকিটের সংখ্যা ১ বা তার বেশি হতে হবে।")
                    continue
                if qty > seats_left:
                    print(f"দুঃখিত, মাত্র {seats_left} টা সিট বাকি")
                    continue
                break

            # যাত্রীর ধরন
            while True:
                ptype = input("যাত্রীর ধরন? (সাধারণ/ছাত্র/শিশু): ").strip()
                if ptype in ("সাধারণ", "ছাত্র", "শিশু"):
                    break
                print("সাধারণ / ছাত্র / শিশু — এর মধ্যে একটি লিখুন।")

            # ---- দাম হিসাব ----
            base = qty * fare

            if ptype == "ছাত্র":
                discount = base * student_discount
                discount_label = "ছাত্র ২০%"
            elif ptype == "শিশু":
                discount = base * child_discount
                discount_label = "শিশু ৫০%"
            else:
                discount = 0
                discount_label = "নেই"

            subtotal = base - discount

            # বাল্ক ছাড় (৫+ টিকিটে মোট দাম থেকে ৳১০০)
            bulk = 0
            if qty >= bulk_qty:
                bulk = bulk_discount

            final = subtotal - bulk

            # ---- আপডেট ----
            seats_left -= qty
            sold_tickets += qty
            total_income += final

            # ---- রসিদ ----
            print("\n" + "=" * 40)
            print("       🎫 বাস টিকিট রসিদ 🎫")
            print("=" * 40)
            print(f"রুট          : ঢাকা → চট্টগ্রাম")
            print(f"যাত্রীর ধরন  : {ptype}")
            print(f"টিকিট সংখ্যা : {qty}")
            print(f"বেস ভাড়া     : {qty} × ৳{fare} = ৳{base:.2f}")
            print(f"ছাড় ({discount_label}) : ৳{discount:.2f}")
            print(f"বাল্ক ছাড়     : ৳{bulk:.2f}")
            print("-" * 40)
            print(f"মোট দিতে হবে  : ৳{final:.2f}")
            print(f"বাকি সিট      : {seats_left}")
            print("=" * 40)

        # ===== অপশন ২: বাকি সিট =====
        elif choice == "2":
            print(f"🪑 বাকি সিট: {seats_left} / {total_seats}")

        # ===== অপশন ৩: আজকের হিসাব =====
        elif choice == "3":
            print("\n📊 আজকের হিসাব")
            print("-" * 40)
            print(f"বিক্রি হওয়া টিকিট : {sold_tickets}")
            print(f"মোট আয়          : ৳{total_income:.2f}")
            print(f"বাকি সিট         : {seats_left}")

        # ===== অপশন ৪: বন্ধ =====
        elif choice == "4":
            print("\n" + "=" * 40)
            print("       📊 দিনশেষে চূড়ান্ত হিসাব 📊")
            print("=" * 40)
            print(f"মোট বিক্রি : {sold_tickets} টিকিট")
            print(f"মোট আয়    : ৳{total_income:.2f}")
            print(f"বাকি সিট   : {seats_left}")
            print("=" * 40)
            print("কাউন্টার বন্ধ। ধন্যবাদ! 🙏")
            break

        # ===== ভুল অপশন =====
        else:
            print("সঠিক অপশন দিন")


# প্রোগ্রাম চালানো
if __name__ == "__main__":
    bus_ticket_counter()