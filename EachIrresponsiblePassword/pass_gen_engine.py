import random, string, tkinter
import tkinter as tk

def generate_pw(length, choices, upper, lower, num, special):
	# define the length of the password
	pass_length = length
	choices = choices
	# character lists
	upper_letters = string.ascii_uppercase
	lower_letters = string.ascii_lowercase
	nums = string.digits
	special_chars = string.punctuation #"!@#$%^&*()-=_+{}[]\|/.,><:';"
	all = ""

	# add / remove list items
	if upper.get() == True:
		all += upper_letters
	if lower.get() == True:
		all += lower_letters
	if num.get() == True:
		all += nums
	if special.get() == True:
		all += special_chars
	if all == "":
		return ("I cannot make bricks without clay.")  # Sherlock Holmes
	if len(all) <= length:
		all += all * 9
	if length <= 0:
		return (
		 "Apologies, Captain…\nI seem to have reached an odd functional impasse.\n I am, uh…stuck."
		)  # lt cmd data
	if length == 1:
		return (
		 "One ring to rule them all,\none ring to find them,\nOne ring to bring them all,\nand in the darkness bind them."
		)
	if length == 42 or length == 7500000:
		return (
		 "Life, the Universe, and Everything.\n There is an answer.\n But, I'll have to think about it."
		)  # deep thought
	if length == 151:
		return (
		 "I See Now That The Circumstances\nOf One's Birth Are Irrelevant.\nIt Is What You Do With The\nGift Of Life That Determines Who You Are."
		)  # Mewtwo
	if length == 237:
		return ("All work and no play makes Jack a dull boy.")  # Jack Torrance
	if length == 616:
		return ("I'm Loyal To Nothing, General... Except The Dream."
		        )  # captain america
	if length == 1984:
		return (
		 "It was merely the substitution of one piece of nonsense for another."
		)  # 1984
	if length == 3000:
		return ("I love you 3000")  # Iron Man
	if length == 9000:
		return ("It’s over 9,000!!!")  # Vegeta
	if length >= 126:
		return ("No soup for you!")  # The Soup Nazi
	if length >= len(all):
		return ("42")

	print("character list : " + str(all))
	print("char list len : " + str(len(all)))

	# pw creation loop
	for x in range(choices):
		passwords = "".join(random.sample(all, length))
		return (passwords)