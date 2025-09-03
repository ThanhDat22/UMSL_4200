"""	Wheather Data Analysis with NumPy """

import numpy as np
import matplotlib.pyplot as plt

def generate_temperatures():
	""" Generate daily high temperatures for 365 days:
		:returns: array of temperatures
		:rtype: numpy.ndarray
	"""
	temps = np.random.uniform(low=20.0, high=39.0, size=365)
	return temps

def count_hot_days(temps):
	""" Counts days above 30 celsius degree
		:param temps: array of temperatures
		:type temps: num.ndarray
		:returns: counted of hot days
		:rtype: int
	"""
	return np.sum(temps > 30)

def update_month(temps, month, increment=2):
	"""	Increase temperatures for input month
		:param temps: array of temperatures
		:type temps: numpy.ndarray
		:param month: month in number
	"""
	month_ranges = {
		'january': (0, 21), 'february': (31, 59), 'march': (59, 90), 'april': (90, 120),
		'may': (120, 151), 'june': (151, 181), 'july': (181, 212), 'august': (212, 243),
		'september': (243, 273), 'october': (273, 304), 'november': (304, 334), 'december': (334, 365)
	}		 

	month_lower = month.lower()

	if month_lower in month_ranges:
		start, end = month_ranges[month_lower]
		temps[start:end] += increment
		print(f"Updated {month} temperatures.")
	else:
		print(f"{month} not a valid month name.")
	
	return temps

def rolling_average(temps, sze = 7):
	""" Compute 7-day rolling average
		:param temps: array of temperatures
		:type temps: numpy.ndarray
		:param sze: size of rolling day, 7 by default
		:type sze: int
		:returns: array of rolling averates
		:rtype: numpy.ndarray
	"""
	weights = np.ones(sze) / sze
	rolling_avgs = np.convolve(temps, weights, mode='valid')
	return rolling_avgs

def plot_rolling_average(rolling_avgs):
	"""	Plot the rolling average
		:param rolling_avgs: array of rolling averages
		:type rolling_avgs: numpy.ndarry
		:returns: None
	"""
	plt.figure(figsize=(10,5))
	plt.plot(rolling_avgs, label='7-day Rolling Average')
	plt.title('Simulated Daily High Temperatures')
	plt.xlabel('Day of Year')
	plt.ylabel('Temperature in Celsius Degree')
	plt.legend()
	plt.show()

def menu(temps):
	""" Menu of choices
		:param temps: array of temperatures
		:type temps: num.ndarray
		:returns: None
	"""
	while True:
		print("\n Weather Data Menu:")
		print("1. Days temperature > 30 Celsius degree count: ")
		print("2. Update a month")
		print("3. Rolling average")
		print("-999 to exit")

		option = input("Enter your option: ").strip()

		if option == '1':
			hotdays = count_hot_days(temps)
			print(f"{hotdays} days above 30 Celsius degree.")
		elif option == '2':
			print(temps)
			month = input("Enter update month: ").strip()
			
			temps = update_month(temps, month)
		elif option == '3':
			rolling_avgs = rolling_average(temps)
			print(f"First 10 values of 7-day rolling average: {rolling_avgs[:10]}")
			plot_rolling_average(rolling_avgs)

		elif option == '-999':
			print("Goodbye")
			break
		else:
			print("Invalid choice. Please try again.")

def main():
	temps = generate_temperatures()
	menu(temps)

if __name__ == '__main__':
	main()