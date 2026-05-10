def to_hexa(n):
	if n==0:
		return "0"
	hexa_digits = "0123456789ABCDEF"
	result = ""
	while n > 0:
		remainder = n%16
		result = hexa_digits[remainder] + result
		n = n//16
	return result

num = int(input("Enter a decimal number: "))
print("(Using Function) Hexadecimal: ", to_hexa(num))


