from manager import *
import getpass

# Load encryption key
key = load_key()
fernet = Fernet(key)

MASTER_PASSWORD = "admin123"


# ---------------- MAIN FUNCTIONS ----------------

def check_master():
    pwd = getpass.getpass("Enter Master Password: ")
    if pwd != MASTER_PASSWORD:
        print("❌ Incorrect master password!")
        exit()
    print("✔ Access Granted\n")


def add_password():
    site = input("Website/App Name: ")
    username = input("Username/Email: ")
    password = getpass.getpass("Password: ")

    encrypted_pass = encrypt(password, fernet)

    db = load_database()
    db[site] = {
        "username": username,
        "password": encrypted_pass
    }
    save_database(db)

    print("✔ Password saved securely!\n")


def view_passwords():
    db = load_database()
    if not db:
        print("No passwords found.\n")
        return

    print("\n----- Saved Passwords -----")
    for site, data in db.items():
        decrypted_pass = decrypt(data["password"], fernet)
        print(f"\nSite: {site}")
        print(f"Username: {data['username']}")
        print(f"Password: {decrypted_pass}")
    print("---------------------------\n")


def search_password():
    site = input("Enter website/app to search: ")
    db = load_database()

    if site not in db:
        print("Not found.\n")
        return

    data = db[site]
    decrypted_pass = decrypt(data["password"], fernet)

    print("\n----- Result -----")
    print(f"Site: {site}")
    print(f"Username: {data['username']}")
    print(f"Password: {decrypted_pass}")
    print("------------------\n")


def menu():
    check_master()

    while True:
        print("==== PASSWORD MANAGER ====")
        print("1. Add Password")
        print("2. View All Passwords")
        print("3. Search Password")
        print("4. Exit")

        choice = input("\nEnter choice: ")

        if choice == "1":
            add_password()
        elif choice == "2":
            view_passwords()
        elif choice == "3":
            search_password()
        elif choice == "4":
            print("Bye 👋")
            break
        else:
            print("Invalid choice!\n")


if __name__ == "__main__":
    menu()
