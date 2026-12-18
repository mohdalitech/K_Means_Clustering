import streamlit as st
import time
st.subheader("K Means Clustering")
st.divider()

#intial points provided 
points={
    "P1":(2,10),
    "P2":(2,5),
    "P3":(8,4),
    "P4":(5,8),
    "P5":(7,5),
    "P6":(6,4),
    "P7":(1,2),
    "P8":(4,9)
}
#intialize the empty cluster and their count
cluster_cnt=3
cluster_1=[]
cluster_2=[]


#initial centroids provided
centroid={
    "C1":(2,10),
    "C2":(5,8),
    "C3":(1,2)
}
st.write("Given points :")
st.table(
    {
        "P1(x,y)":points["P1"],
        "P2(x,y)":points["P2"],
        "P3(x,y)":points["P3"],
        "P4(x,y)":points["P4"],
        "P5(x,y)":points["P5"],
        "P6(x,y)":points["P6"],
        "P7(x,y)":points["P7"],
        "P8(x,y)":points["P8"]
    },
    width="content"
)
st.write("Given initial centroids :")
st.table(
    {
        "C1(x,y)":centroid["C1"],
        "C2(x,y)":centroid["C2"],
        "C3(x,y)":centroid["C3"],
    },
    width="content"
)
st.divider()
def calculateDistance(points,centroid):
    for point in points.keys(): #point: store one point(P1 to P6) at a time
        first_pt=points[point][0] #2
        second_pt=points[point][1] #2
        distance={}
        for center in centroid.keys():
            first_cen=centroid[center][0] #2
            second_cen=centroid[center][1] #2
            distance[center]=abs((first_pt-first_cen))+abs((second_pt-second_cen))
        near_cluster=min(distance,key=distance.get)
        if near_cluster=="C1":
            cluster_1.append(point)
        else:
            cluster_2.append(point)
    st.write_stream(
        time.sleep(0.1) or char for char in f"Cluster 1 obtained : {cluster_1}"
    )
    st.write_stream(
            time.sleep(0.1) or char for char in f"Cluster 2 obtained : {cluster_2}"
        ) 
def calculateCentroid():
    sum_x=0
    sum_y=0
    new_centroid={}
    for  ele_1 in cluster_1:
        sum_x+=points[ele_1][0] #sum of all x coordinates of cluster 1
        sum_y+=points[ele_1][1] #sum of all y coordinates of cluster 1
    new_centroid["C1"]=(sum_x/len(cluster_1),sum_y/len(cluster_1))

    sum_x=0
    sum_y=0
    for ele_2 in cluster_2:
        sum_x+=points[ele_2][0] #sum of all x coordinates of cluster 2
        sum_y+=points[ele_2][1] #sum of all y coordinates of cluster 2
    new_centroid["C2"]=(sum_x/len(cluster_2),sum_y/len(cluster_2))
    centroid.update(new_centroid)
calculateDistance(points,centroid)
calculateCentroid()
st.divider()

while True:
    cluster_1_copy=cluster_1.copy()
    cluster_2_copy=cluster_2.copy()

    cluster_1.clear()
    cluster_2.clear()

    calculateDistance(points,centroid)
    if(cluster_1_copy==cluster_1 and cluster_2_copy==cluster_2): #stopping condition
        break
    calculateCentroid()
    st.divider()