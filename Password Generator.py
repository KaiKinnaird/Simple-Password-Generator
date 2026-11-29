import secrets
import string

SYMBOLS = "!@#$%^&*()-_=+[]{};:,.?"


def generate_password(length=16, use_upper=True, use_digits=True, use_symbols=True):
    """Return a random password of the given length."""
    # Build the groups of characters we are allowed to use
    groups = [string.ascii_lowercase]
    if use_upper:
        groups.append(string.ascii_uppercase)
    if use_digits:
        groups.append(string.digits)
    if use_symbols:
        groups.append(SYMBOLS)

    if length < len(groups):
        raise ValueError(f"Length must be at least {len(groups)} for these options.")

    # Guarantee at least one character from every selected group
    password = [secrets.choice(group) for group in groups]

    # Fill the remaining spaces from all allowed characters
    all_chars = "".join(groups)
    password += [secrets.choice(all_chars) for _ in range(length - len(password))]

    # Shuffle so the guaranteed characters are not always at the start
    secrets.SystemRandom().shuffle(password)
    return "".join(password)


def ask_yes_no(question):
    """Keep asking until the user answers y or n."""
    while True:
        answer = input(f"{question} (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please type y or n.")


def ask_length():
    """Keep asking until the user enters a sensible number."""
    while True:
        value = input("Password length (8-128, default 16): ").strip()
        if value == "":
            return 16
        if value.isdigit() and 8 <= int(value) <= 128:
            return int(value)
        print("Please enter a number between 8 and 128.")


def main():
    print("=== Password Generator ===")
    length = ask_length()
    use_upper = ask_yes_no("Include uppercase letters?")
    use_digits = ask_yes_no("Include numbers?")
    use_symbols = ask_yes_no("Include symbols?")

    while True:
        print("\nYour password:", generate_password(length, use_upper, use_digits, use_symbols))
        if not ask_yes_no("Generate another?"):
            break


if __name__ == "__main__":
    main()
