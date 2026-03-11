import numpy as np
from scipy import stats

data = np.array([45, 60, 45, 50, 50, 60])

mean = np.mean(data)
median = np.median(data)
mode = stats.mode(data)

print("mean:", mean)
print("median:", median)
print("mode:", mode.mode, "count:", mode.count)