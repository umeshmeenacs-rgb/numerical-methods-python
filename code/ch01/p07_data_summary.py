# Program 1.7: Working with a small data set
# Monthly mean temperatures (deg C) for an imaginary city; illustrative values only.
import numpy as np
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
temp = np.array([15.2, 18.1, 23.6, 29.4, 33.8, 34.1,
                 31.0, 29.9, 29.2, 26.0, 20.7, 16.3])

print("Mean temperature  :", round(temp.mean(), 2), "deg C")
print("Hottest month     :", months[int(np.argmax(temp))], temp.max())
print("Coldest month     :", months[int(np.argmin(temp))], temp.min())
print("Months above 30 C :", [m for m, t in zip(months, temp) if t > 30])
print("Month-to-month change:", np.round(np.diff(temp), 1))

plt.plot(months, temp, "o-")
plt.ylabel("Temperature (deg C)")
plt.title("Monthly mean temperature (illustrative data)")
plt.savefig("p07_temperature.png", dpi=150)
plt.show()
