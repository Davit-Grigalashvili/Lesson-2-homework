##########################################
#1 vriables and types
##########################################

# person_name = "Davit"       # String
# person_age = 43             # Integer
# height_meters = 1.79        # Float
# is_Davit_Georgian = True   # Boolean


# print(person_name, type(person_name))
# print(person_age, type(person_age))
# print(height_meters, type(height_meters))
# print(is_Davit_Georgian, type(is_Davit_Georgian))

#########################################
# 2 Input conversion
#########################################


# birth_year = input("Enter your birth year: ")

# birth_year = int(birth_year)

# approximate_age = 2026 - birth_year

# print("Your approximate age is:", approximate_age)


##########################################
# 3 bool practice
##########################################  

number = int(input("Enter a number: "))

is_positive = number > 0
is_negative = number < 0
is_zero = number == 0


is_even = number % 2 == 0
is_odd = number % 2 != 0




if is_positive:
    print("The number is positive.")
elif is_negative:
    print("The number is negative.")
else:
    print("The number is zero.")


if is_even:
    print("The number is even.")
else:
    print("The number is odd.")
