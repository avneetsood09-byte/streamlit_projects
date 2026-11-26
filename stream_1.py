
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Student Dashboard", layout="wide")

st.title("🎓 Student Performance Dashboard")

data = {
    "Student": ["Amit", "Riya", "Rahul", "Neha", "Karan",
                "Priya", "Ankit", "Simran"],
    "Maths": [85, 92, 67, 78, 90, 88, 72, 95],
    "Python": [90, 95, 70, 82, 85, 91, 75, 96],
    "DBMS": [80, 89, 75, 85, 92, 87, 78, 93]
}

df = pd.DataFrame(data)
df["Average"] = df[["Maths", "Python", "DBMS"]].mean(axis=1)

st.sidebar.header("Filters")
minimum = st.sidebar.slider("Minimum Average Marks", 0, 100, 0)

filtered = df[df["Average"] >= minimum]

c1, c2, c3 = st.columns(3)

c1.metric("Total Students", len(filtered))
c2.metric("Average Marks", round(filtered["Average"].mean(), 2))
c3.metric("Highest Marks", round(filtered["Average"].max(), 2))

st.subheader("Student Records")
st.dataframe(filtered, use_container_width=True)

st.subheader("Subject-wise Performance")

fig = px.bar(
    filtered,
    x="Student",
    y=["Maths", "Python", "DBMS"],
    barmode="group",
    title="Marks Comparison"
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("Average Performance")
fig2 = px.pie(
    filtered,
    names="Student",
    values="Average",
    title="Student Average Marks Distribution"
)

st.plotly_chart(fig2, use_container_width=True)
