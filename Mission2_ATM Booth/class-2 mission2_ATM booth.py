def atm_machine():
    # ---- সেটআপ ----
    balance = 25000
    correct_pin = "1234"
    max_withdraw = 20000
    max_attempts = 3

    # ===== ধাপ ১: PIN চেক =====
    attempts = 0
    while attempts < max_attempts:
        pin = input("আপনার PIN দিন: ").strip()

        if pin == correct_pin:
            print("✅ PIN সঠিক, স্বাগতম!\n")
            break
        else:
            attempts += 1
            remaining = max_attempts - attempts
            if remaining > 0:
                print(f"❌ ভুল PIN! আরও {remaining} বার সুযোগ বাকি।")
            else:
                print("আপনার কার্ড আটকে গেছে 🔒")
                return

    # ===== ধাপ ২: টাকা তোলা (বোনাস: বারবার লেনদেন) =====
    while True:
        print(f"বর্তমান ব্যালান্স: ৳{balance:.2f}")

        # টাকার পরিমাণ নিন ও ভ্যালিডেট করুন
        while True:
            try:
                amount = float(input("কত টাকা তুলতে চান? "))
            except ValueError:
                print("সঠিক সংখ্যা লিখুন।")
                continue

            if amount == 0:
                print("লেনদেন বাতিল হয়েছে।")
                return
            if amount % 500 != 0:
                print("৳500-এর গুণিতক দিন")
                continue
            if amount > max_withdraw:
                print("একবারে সর্বোচ্চ ৳20,000")
                continue
            if amount > balance:
                print("ব্যালান্স যথেষ্ট নেই")
                continue
            break  # সব চেক পাস

        # ===== ধাপ ৩: নোট হিসাব =====
        amount_int = int(amount)
        notes_1000 = amount_int // 1000
        remaining = amount_int % 1000
        notes_500 = remaining // 500

        # ব্যালান্স আপডেট
        balance -= amount_int

        # ===== রসিদ =====
        print("\n" + "=" * 35)
        print("        🏧 লেনদেন রসিদ 🏧")
        print("=" * 35)
        print(f"তুলেছেন        : ৳{amount_int:,}")
        if notes_1000 > 0:
            print(f"৳1000 নোট      : {notes_1000} টা")
        if notes_500 > 0:
            print(f"৳500 নোট       : {notes_500} টা")
        print("-" * 35)
        print(f"বাকি ব্যালান্স : ৳{balance:,.2f}")
        print("=" * 35)

        # ===== বোনাস: আরেকটা লেনদেন? =====
        again = input("\nআরেকটা লেনদেন করবেন? (y/n): ").strip().lower()
        if again != "y":
            print("ধন্যবাদ! আবার আসবেন। 🙏")
            break


# প্রোগ্রাম চালানো
if __name__ == "__main__":
    atm_machine()