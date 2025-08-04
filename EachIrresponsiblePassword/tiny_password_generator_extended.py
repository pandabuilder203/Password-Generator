import random, string

characters = string.printable.strip()


def generate_password(length, choices):
	password_length = length  #int(input("How many characters do you need : "))
	password_choices = choices  #int(input("How many passwords do you need : "))
	pw_list = []
	for e in range(password_choices):
		password = ""
		for e in range(password_length):
			password_char = random.choice(characters)
			password = password + password_char
		pw_list.append(password)
		print(password)
	print("Password List : ", pw_list)
	return (pw_list)