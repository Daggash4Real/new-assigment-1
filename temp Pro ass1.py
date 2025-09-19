import matplotlib.pyplot as plt

# Sample data (you can replace this with your own numbers)
data = [12, 15, 20, 20, 22, 23, 23, 25, 30, 30, 30, 32, 35, 36, 40, 42, 45, 50]

# Create histogram
plt.hist(data, bins=8, edgecolor='black', alpha=0.7)

# Add labels and title
plt.xlabel("Value Range")
plt.ylabel("Frequency")
plt.title("Histogram Example")

# Show the plot
plt.show()


import matplotlib.pyplot as plt

# Sample data (replace with your own)
data = [7, 8, 5, 6, 8, 9, 5, 6, 7, 10, 12, 13, 7, 8, 6, 14, 15]

# Create box plot
plt.boxplot(data, patch_artist=True, boxprops=dict(facecolor="skyblue"))

# Add labels and title
plt.ylabel("Values")
plt.title("Box Plot Example")

# Show plot
plt.show()

import matplotlib.pyplot as plt

# Sample data for Group A
x_a = [5, 7, 8, 7, 6, 9, 5, 6]
y_a = [99, 86, 87, 88, 100, 86, 103, 87]

# Sample data for Group B
x_b = [2, 3, 4, 5, 6, 7, 8]
y_b = [100, 105, 84, 105, 90, 99, 110]

# Create scatter plots
plt.scatter(x_a, y_a, color="blue", label="Group A", marker="o")
plt.scatter(x_b, y_b, color="red", label="Group B", marker="^")

# Add labels, legend, and title
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.title("Scatter Plot with Different Groups")
plt.legend()

# Show plot
plt.show()


import matplotlib.pyplot as plt

# Sample data
categories = ["Apples", "Bananas", "Cherries", "Dates", "Elderberries"]
values = [23, 17, 35, 29, 12]

# Create bar chart
plt.bar(categories, values, color="skyblue", edgecolor="black")

# Add labels and title
plt.xlabel("Fruits")
plt.ylabel("Quantity")
plt.title("Fruit Quantities")

# Show chart
plt.show()


import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# Sample 5x5 data (random numbers)
data = np.random.rand(5, 5)

# Create heatmap
sns.heatmap(data, annot=True, cmap="YlGnBu")

# Add title
plt.title("Heatmap Example")

# Show plot
plt.show()



