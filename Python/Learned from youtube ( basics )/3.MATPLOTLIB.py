# Mathplotlib , a python library for creating static, animated, and interactive visualizations.
# line graph, bar graph, histogram, scatter plot, pie charts etc.
# customization of plots like titles, labels, legends, colors, and styles.
""" 
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib
print(matplotlib.__version__)  # Check the version of matplotlib

# pyplot module provide a MATLAB-like interface for plotting
x = [2023, 2024, 2025, 2026]  # x coordinates
y = [15, 25, 30, 20]  # y coordinates

plt.plot(x, y)  # plot the points, but does not display them yet
plt.title("Sample Line Graph", fontsize=16, family='serif',
          fontweight='bold', color='black')  # add a title
plt.xlabel("Year", fontsize=12, family='serif',
           fontweight='bold', color='cyan')  # label for x-axis
plt.ylabel("Values", fontsize=12, family='serif',
           fontweight='bold', color='magenta')  # label for y-axis

# customize tick parameters
plt.tick_params(axis='both', labelsize=10, labelcolor='blue')

# add grid lines for better readability
plt.grid(axis="x", linewidth=2, color="lightgray", linestyle="-")
plt.show()  # display the plot

# using numpy for data manipulation
x = np.array([2023, 2024, 2025, 2026])
y = np.array([15, 25, 30, 20])
plt.plot(x, y)
plt.show()

# Plot customization
# different markers for each point, o=circle, s=square, ^=triangle, D=diamond
markers = ['o', 's', '^', 'D']
# different sizes for each marker, in points, 1 point = 1/72 inch
ms or markersize = [8, 10, 12, 14]
# different face colors for each marker or specifically use color picker to choose colors, e.g. #FF5733
mfc or markerfacecolors = ['yellow', 'cyan', 'orange', 'pink']
mec or markeredgecolor = 'black'  # edge color for all markers
mew or markeredgewidth = 1.5  # edge width for all markers
linestyle = '--'  # dashed line style, other options: '-', '-.', ':', 'None', solid line
linewidth = 2  # line width
color = 'blue'  # line color, e.g. 'blue', 'green', '#FF5733'


# example for multiple lines with different styles
x = np.array([2023, 2024, 2025, 2026])
y1 = np.array([15, 25, 30, 20])
y2 = np.array([10, 20, 25, 30])
line_style = dict(marker="o", markersize=8, markerfacecolor='red', markeredgecolor='black',
                  markeredgewidth=1.5, linestyle='--', linewidth=2, color='blue')
# **line_style unpacks the dictionary to pass as keyword arguments
plt.plot(x, y1, **line_style)
plt.plot(x, y2, **line_style)
plt.show()

# Bar Graph (compare categories of data by representing them as rectangular bars)
categories = ['A', 'B', 'C', 'D']
values = [25, 40, 30, 35]
plt.bar(categories, values, color=[
        'red', 'blue', 'green', 'orange'], edgecolor='black', linewidth=1.5)  # for vertical bars
plt.barh(categories, values, color=[
         # for horizontal bars
         'red', 'blue', 'green', 'orange'], edgecolor='black', linewidth=1.5)
plt.title("Sample Bar Graph")
plt.xlabel("Categories")
plt.ylabel("Values")
plt.show()

# pie chart (circular chart dividing intp slices to show percentage of the total , good for visualization distribution among categories).
label = ['A', 'B', 'C', 'D']
sizes = [25, 40, 30, 35]
color = ['gold', 'lightcoral', 'lightskyblue', 'lightgreen']
# autopct to display percentage on each slice, explode to separate a slice, shadow for 3D effect, startangle to rotate the chart
plt.pie(sizes, labels=label, autopct='%1.1f%%', colors=color,
        explode=[0.1, 0, 0, 0], shadow=True, startangle=180)
plt.title("Sample Pie Chart")
plt.show()


# Scatter Plot (shows the relationship between two variables by plotting points ,which helps to identify correlations or patterns)
# e.g student grades vs study hours

x = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]  # study hours
y = [55, 60, 65, 70, 72, 75, 78, 80, 85, 90, 95]  # grades
# s=size of markers, alpha=transparency
plt.scatter(x, y, color='purple', alpha=0.7, s=200)
plt.title("Study Hours vs Grades")
plt.xlabel("Study Hours")
plt.ylabel("Grades")
plt.legend(["Grades"])
plt.show()


# Histogram (represents the distribution of numerical data by dividing it into intervals)

# generate random scores with normal distribution. loc=mean, scale=stddeviation, size=number of samples
scores = np.random.normal(loc=75, scale=10, size=1000)
scores = np.clip(scores, 0, 100)  # clip scores to be between 0 and 100
# bins=number of intervals
plt.hist(scores, bins=30, color='black', edgecolor='black')
plt.title("Distribution of Scores")
plt.xlabel("Scores")
plt.ylabel("Frequency")
plt.show()


# Subplots (multiple plots in a single figure for comparison)

# Figure = The entire canvas
# Ax = a single plot (subplot) within the figure

x = np.array([1, 2, 3, 4, 5])
figure, axes = plt.subplots(2, 2)  # 2 rows, 2 columns of subplots

axes[0, 0].plot(x, x*2, color='red')
axes[0, 0].set_title("x*2")

axes[0, 1].plot(x, x**2, color='blue')
axes[0, 1].set_title("x^2")

axes[1, 0].plot(x, x**3, color='green')
axes[1, 0].set_title("x^3")

axes[1, 1].plot(x, x**4, color='purple')
axes[1, 1].set_title("x^4")

plt.tight_layout()  # adjust spacing between subplots
plt.show()


# PANDAS + MATPLOTLIB (data analysis and visualization)
# first import pandas as pd and matplotlib.pyplot as plt.
df = pd.read_csv("data.csv")  # load data from CSV file
# count occurrences of each category in 'Type1' column
type_count = df["Type1"].value_counts(ascending=True)
plt.barh(type_count.index, type_count.values, color='teal',
         edgecolor='black', linewidth=1.5)  # horizontal bar graph
plt.title("Count of Each Type1 Category")
plt.tight_layout()
plt.show()

# END OF MATPLOTLIB TUTORIAL

"""
