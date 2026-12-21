def fibonacci(n:int):
	"""Return the first n numbers in the Fibonacci series."""
	series = []
	a, b = 0, 1

	for i in range(n):
		series.append(a)
		a, b = b, a + b

	return series

