# Password Generator Application
import random
import string

def generate_password(length):
	if length < 4:
		print("Password length should be at least 4.")
		return None
	
	chars = string.ascii_letters + string.digits + string.punctuation

	password = [
		random.choice(string.ascii_lowercase),
		random.choice(string.ascii_uppercase),
		random.choice(string.digits),
		random.choice(string.punctuation)
	]

	password += random.choices(chars, k=length-4)
	random.shuffle(password)
	return ''.join(password)

if __name__ == "__main__":
	try:
		length = int(input("Enter desired password length: "))
		pwd = generate_password(length)
		if pwd:
			print("Generated password:", pwd)
	except ValueError:
		print("Please enter a valid number.")
