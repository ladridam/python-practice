hexa_digits = "0123456789ABCDF"
octal_digits = "012345678"
binary_digits = "01"

num = int(input("Enter a number: "))

#hexa
if num==0:
	print("Hexadecimal: 000\n Octal: 000\n: Binary: 0000")
else:
	result = ""
	while num > 0:
		remainder = num%16
		hexa_result = hexa_digits[remainder] + result
		num = num//16
	print("Hexadecimal: ", hexa_result)

#octal

