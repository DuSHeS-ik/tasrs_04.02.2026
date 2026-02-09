def who_are_you_and_hello():
    while True:
        name = input().strip()

        if len(name.split()) != 1 or not name.isalpha() or name.lower() == name or name.upper() == name:
            continue

        if name[0].isupper() and all(c.islower() for c in name[1:]):
            break

    print(f"Привет, {name}!")