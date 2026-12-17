def myfunc(n):
	return abs(n-50)

lst=[100,45,67,89]
lst.sort(key = myfunc)
print(lst)
