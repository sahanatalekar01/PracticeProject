import random
import string

def generate_password():
    print("🔒 Secure Password Generator")
    print("---------------------------")
    
    length = int(input("Enter desired password length (minimum 8): "))
    if length < 8:
        print("⚠️ Length too short! Setting it to 8 characters for security.")
        length = 8

    characters = string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choice(characters) for i in range(length))
    
    print(f"\n🚀 Your secure password is: {password}\n")

if __name__ == "__main__":
    generate_password()