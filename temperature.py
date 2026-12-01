temperature = input("Enter F or C followed by the number ")
if temperature[0]=='f' or temperature[0]=='c':
    print("Valid input")
unit = temperature[0]
value = float(temperature[1:])

if unit == 'F':
    celsius = (value - 32) * 5 / 9
    print(f"{celsius:.2f} C")
elif unit == 'C':
    fahrenheit = 9 / 5 * value + 32
    print(f"{fahrenheit:.2f} F")
else:
    print("input error")