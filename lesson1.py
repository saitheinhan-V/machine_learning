import numpy as np
from scipy import stats

data = np.array([45, 60, 45, 50, 50, 60])

mean = np.mean(data)
median = np.median(data)
mode = stats.mode(data)

print("mean:", mean)
print("median:", median)
print("mode:", mode.mode, "count:", mode.count)

#standard deviation
speed = [86,87,88,86,87,85,86]

x = np.std(speed)

print("Standard deviation",x)

#percentile
ages = [5,31,43,48,50,41,7,11,15,39,80,82,32,2,8,6,25,36,27,61,31]
#the age at which 90% of the people are younger than that age
x = np.percentile(ages, 90)

print("Percentile:", x)