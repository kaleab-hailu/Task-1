"""Description:
Use a CSV file containing weather
information (Date, Temperature,
Humidity, etc.) and calculate:
The average temperature
The hottest and coldest days
Goal:
Understand how to analyze and visualize
data using Python.
You’ll learn:
Reading data with Pandas
Finding averages, max, and min
Visualizing results using Matplotlib or
Seaborn"""



import pandas as pd 
import matplotlib.pyplot as plt #for data visualization
import seaborn as sns

data = pd.read_csv("weather.csv")
print("Here is the uploaded data set:\n")

print(data.head()) 

#Calculate the basic statistics (additionals)

maxTemp = data["Temperature"].max()
minTemp = data["Temperature"].min()
avgTemp = data["Temperature"].mean()
avgHumidity = data["Humidity"].mean()

hottest_day= data.loc [data["Temperature"].idxmax()] #Identify the row with the hughest temprature and assign its index to hottest_day]
coldest_day= data.loc [data["Temperature"].idxmin()] #Identify the row with the lowest temprature and assign its index to coldest_day]

#Display the maximun, minimum, average temperature and average humidity.

print("\n***Weather Statistics:*** \n")
print(f"Maximum Temperature : {maxTemp}°C") #f is for formatted string literals"
print(f"Minimum Temperature : {minTemp}°C")
print(f"Average Temperature : {avgTemp:.2f}°C")
print(f"Average Humidity    : {avgHumidity:.2f}%")

#Display the Date, Temperature and Humidity of the hottest and coldest days.

print("\n***Hottest and Coldest Days:*** \n")
print(f"Hottest Day : {hottest_day ['Date']} ({hottest_day['Temperature']}°C, {hottest_day['Humidity']}% humidity)")
print(f"Coldest Day : {coldest_day ['Date']} ({coldest_day['Temperature']}°C, {coldest_day['Humidity']}% humidity)")


plt.figure(figsize=(8, 5)) #Set the figure to draw on
sns.lineplot(x="Date", y="Temperature", data=data, marker="o", color="orange") #assign the values for x and y axis and create a marker
plt.title("Temperature Trend") #Title of the plot
#Lables for the axes

plt.xlabel("Date") 
plt.ylabel("Temperature (°C)")

plt.xticks(rotation=45)  # rotate dates so they don’t overlap

plt.show() #Display the plot









