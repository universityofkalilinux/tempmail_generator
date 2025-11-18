import random
import string
import os

DATA_FILE = "saved_emails.txt"

def generate_random_email():
    domains = ["example.com", "testmail.com", "temp.org"]
    username_length = 10
    username = ''.join(random.choices(string.ascii_lowercase + string.digits, k=username_length))
    domain = random.choice(domains)
    return f"{username}@{domain}"

def generate_random_password(length=12):
    characters = string.ascii_letters + string.digits + "!@#$%^&*()"
    password = ''.join(random.choices(characters, k=length))
    return password

def save_credentials(email, password):
    """Save email and password to file"""
    with open(DATA_FILE, 'a') as f:
        f.write(f"{email},{password}\n")
    print("📧 Credentials saved successfully.")

def load_saved_credentials():
    """Load all saved emails and passwords."""
    if not os.path.exists(DATA_FILE):
        print("📭 No saved email addresses.")
        return []

    with open(DATA_FILE, 'r') as f:
        lines = f.readlines()
    
    credentials = []
    for line in lines:
        parts = line.strip().split(',')
        if len(parts) == 2:
            credentials.append((parts[0], parts[1]))
    return credentials

def show_saved_emails():
    """Print previously generated emails with passwords."""
    credentials = load_saved_credentials()
    if not credentials:
        print("📭 No saved email addresses yet.")
        return
    
    print("\n📬 Previously Generated Credentials:")
    for idx, (email, password) in enumerate(credentials):
        print(f"{idx + 1}. Email: {email}")
        print(f"   Password: {password}\n")

def delete_previous_credentials():
    """Clear saved credentials"""
    if os.path.exists(DATA_FILE):
        os.remove(DATA_FILE)
        print("🗑️ Cleared all saved credentials.")
    else:
        print("✅ No credentials to clear.")

def main():
    while True:
        choice = input("\nEnter:\n1 ➤ Generate New Email & Password\n2 ➤ Refresh / View Saved Emails\n3 ➤ Clear All Saved Data\nq/Q ➤ Quit\n👉 ").lower()

        if choice == '1':
            email = generate_random_email()
            password = generate_random_password()
            
            print("\n🔐 Generated Credentials:")
            print(f"📧 Email: {email}")
            print(f"🔑 Password: {password}")
            
            save_credentials(email, password)

        elif choice == '2':
            show_saved_emails()

        elif choice == '3':
            delete_previous_credentials()

        elif choice in ['q', 'quit']:
            print("👋 Goodbye!")
            break

        else:
            print("🚫 Invalid option! Try again.")

if __name__ == "__main__":
    main()
