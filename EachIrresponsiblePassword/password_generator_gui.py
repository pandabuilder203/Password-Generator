import tkinter as tk
from tkinter import *
import random
import string
from tiny_password_generator_extended import *
from pass_gen_engine import *
import pyperclip

# create app window
global root
root = tk.Tk()
root.title("Password Generator")
root.geometry("480x320")
root.configure(background="thistle1")
root.columnconfigure((0, 1, 2, 3), weight=1)
root.rowconfigure((0, 1, 2, 3), weight=1, uniform='a')
root.resizable(True, True)
root.grid_propagate(False)

# default args for password generator
length = 12
choices = 1

# font object
fontobj = ("Arial", 12, "normal")


# pw engine
def gen_pw():
	global password, length
	type_len()
	new_pass()
	#password = generate_password(length, choices)
	#print("ext tiny password engine output : " + str(password))
	pass


# bind enter key to entry widget
def enter_key(event):
	print("enter key pressed")
	gen_pw()
	pass


# copy password to clipboard
def copy_btn():
	global txt_data
	if output.cget("text"):
		txt_data = output.cget("text")
		pyperclip.copy(txt_data)
		copy = pyperclip.paste()
		print("test copy : " + str(copy))
		print("Copied Function Result : " + str(output.cget("text")))
		print("Text Data Input : " + txt_data)
	pass


# main engine: pass_gen_engine
def new_pass():
	# pass input to pw generator
	password = generate_pw(length, choices, upper_chars, lower_chars, num_chars,
	                       spec_chars)
	# update password output
	output.config(text=password)
	# password settings write to console
	print("length : " + str(length))
	print("choices : " + str(choices))
	print("special : " + str(spec_chars.get()))
	print("numbers : " + str(num_chars.get()))
	print("upper : " + str(upper_chars.get()))
	print("lower : " + str(lower_chars.get()))
	print("New Password Output : " + str(password) + "\n")
	pass


# count down btn function
def counter_down():
	global length
	print("counter down called")
	length -= 1
	print(str(length))
	len_var.set(length)
	pass


# count up btn function
def counter_up():
	global length
	print("counter up called")
	length += 1
	print(str(length))
	len_var.set(length)
	pass


# translate length input to int
def type_len():
	global length
	length = int(input_len.get())
	print("translate length input")
	pass


# special characters check box
spec_chars = BooleanVar()
spec_chars.set(True)
Checkbutton(root,
            text='Special',
            justify="center",
            variable=spec_chars,
            onvalue=True,
            offvalue=False,
            background="sky blue",
            font=fontobj).grid(row=0,
                               rowspan=1,
                               column=0,
                               columnspan=1,
                               sticky=NSEW,
                               padx=2,
                               pady=2)
# number characters check box
num_chars = BooleanVar()
num_chars.set(True)
Checkbutton(root,
            text='Numbers',
            justify="center",
            variable=num_chars,
            onvalue=True,
            offvalue=False,
            background="sky blue",
            font=fontobj).grid(row=0,
                               rowspan=1,
                               column=1,
                               columnspan=1,
                               sticky=NSEW,
                               padx=2,
                               pady=2)
# upper characters check box
upper_chars = BooleanVar()
upper_chars.set(True)
Checkbutton(root,
            text='Upper',
            justify="center",
            variable=upper_chars,
            onvalue=True,
            offvalue=False,
            background="sky blue",
            font=fontobj).grid(row=0,
                               rowspan=1,
                               column=2,
                               columnspan=1,
                               sticky=NSEW,
                               padx=2,
                               pady=2)
# lower characters check box
lower_chars = BooleanVar()
lower_chars.set(True)
Checkbutton(root,
            text='Lower',
            justify="center",
            variable=lower_chars,
            onvalue=True,
            offvalue=False,
            background="sky blue",
            font=fontobj).grid(row=0,
                               rowspan=1,
                               column=3,
                               columnspan=1,
                               sticky=NSEW,
                               padx=2,
                               pady=2)

# down counter button
inc_counter_down = tk.Button(root,
                             text="-",
                             justify="center",
                             command=counter_down,
                             font=("Arial", 20, "normal"))
inc_counter_down.config(background="orange3")
inc_counter_down.grid(row=1,
                      rowspan=1,
                      column=0,
                      columnspan=1,
                      sticky=NSEW,
                      padx=2,
                      pady=2)

# up counter button
inc_counter_up = tk.Button(root,
                           text="+",
                           justify="center",
                           command=counter_up,
                           font=fontobj)
inc_counter_up.config(background="SeaGreen4")
inc_counter_up.grid(row=1,
                    rowspan=1,
                    column=1,
                    columnspan=1,
                    sticky=NSEW,
                    padx=2,
                    pady=2)

# password length input entry box
len_var = IntVar()
len_var.set(length)
input_len = tk.Entry(root,
                     textvariable=len_var,
                     justify="center",
                     background="sky blue",
                     font=fontobj)
input_len.bind('<Return>', enter_key)  # bind enter key to pw gen engine
input_len.bind('<KP_Enter>',
               enter_key)  # bind numpad enter/return key to pw gen engine
input_len.grid(row=1,
               rowspan=1,
               column=2,
               columnspan=1,
               sticky=NSEW,
               padx=2,
               pady=2,
               ipadx=2,
               ipady=2)

# copy password button
copy_pw = tk.Button(root,
                    text="Copy",
                    font=fontobj,
                    justify="center",
                    command=copy_btn)
copy_pw.config(background="ivory3")
copy_pw.grid(
 row=1,
 rowspan=1,
 column=3,
 columnspan=1,
 sticky=NSEW,
 padx=2,
 pady=2,
)

# generate pw button
gen_pw_btn = tk.Button(root,
                       text="Generate",
                       font=fontobj,
                       justify="center",
                       command=gen_pw)
gen_pw_btn.config(background="ivory4")
gen_pw_btn.grid(
 row=2,
 rowspan=2,
 column=0,
 columnspan=2,
 sticky=NSEW,
 padx=2,
 pady=2,
)

# display password box
output = tk.Label(root,
                  text="Password Shows Here",
                  font=fontobj,
                  justify="center")
output.config(background="SeaGreen1")
output.grid(
 row=2,
 rowspan=2,
 column=2,
 columnspan=2,
 sticky=NSEW,
 padx=2,
 pady=2,
)

# start loop
root.mainloop()
