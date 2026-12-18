# K-Means Clustering using Python

## 📌 Overview

This project demonstrates the implementation of the **K-Means Clustering Algorithm** using Python and Streamlit.

The program takes a predefined set of coordinate points and initial centroids, calculates the distance between each point and the centroids, and assigns points to clusters based on their nearest centroid.

It also iteratively recalculates centroid positions until the cluster assignments become stable.

## 🚀 Features

- Displays predefined coordinate points.
- Displays initial centroid positions.
- Calculates distances using the Manhattan Distance Formula.
- Assigns points to their nearest clusters.
- Recalculates centroid positions using the mean of coordinates.
- Repeats clustering until the assignments remain unchanged.
- Uses Streamlit to display the execution process.

## 🛠️ Technologies Used

- **Python** – Core programming language.
- **Streamlit** – Interactive user interface.
- **Time Module** – Adds a typewriter-style output effect.

## ⚙️ Algorithm Workflow

1. Define a dataset containing coordinate points.
2. Initialize the centroids.
3. Calculate the distance between each point and the centroids.
4. Assign each point to its nearest cluster.
5. Calculate new centroid positions using the mean of the coordinates.
6. Repeat the clustering process.
7. Compare previous and current cluster assignments.
8. Stop when the cluster assignments become stable.

## 📐 Distance Formula

This implementation uses Manhattan Distance:

distance =|x1-y1|+|x2-y2|
The new centroid is calculated using:
sum(x)/n, sum(y)/n


## 🎯 Learning Outcomes

Through this project, I explored:

- Implementation of clustering logic using Python.
- Working with dictionaries and lists.
- Calculating distances between coordinate points.
- Understanding centroid recalculation.
- Using loops and conditional statements to implement iterative algorithms.
- Implementing a stopping condition to terminate the algorithm.

## 👨‍💻 Author

**Mohd Ali**

B.Tech Computer Science and Engineering Student


---
