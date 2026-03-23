import matplotlib.pyplot as plt
import numpy as np

# Data for the bar graph
categories = np.array(["A", "B", "C", "D"])
values = np.array([3, 8, 1, 10])

# Create the bar graph
plt.bar(categories, values)

# Add labels and a title for clarity
plt.xlabel("Categories", fontweight='bold')
plt.ylabel("Values", fontweight='bold')
plt.title("Simple Bar Graph Example")

# Display the graph
plt.show()

