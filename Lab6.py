import streamlit as st
import pandas as pd

# 1. Title and Description
st.title("Student Performance Analytics Dashboard")
st.write("A simple dashboard to view student data and statistics.")

# 2. Load Dataset
df = pd.read_csv("Student_Performance.csv")

# 3. Sidebar Filters
st.sidebar.header("Filters")

# Get unique lists for defaults
all_depts = df["Department"].unique()
all_sems = df["Semester"].unique()

selected_dept = st.sidebar.multiselect("Department", all_depts)
selected_sem = st.sidebar.multiselect("Semester", all_sems)
selected_att = st.sidebar.slider("Attendance Range", float(df["Attendance"].min()), float(df["Attendance"].max()), (float(df["Attendance"].min()), float(df["Attendance"].max())))

# If filters are empty, use ALL values instead
if not selected_dept:
    selected_dept = all_depts

if not selected_sem:
    selected_sem = all_sems

# Apply Filters
filtered_df = df[
    df["Department"].isin(selected_dept) & 
    df["Semester"].isin(selected_sem) & 
    df["Attendance"].between(selected_att[0], selected_att[1])
]

# 4. Summary Statistics & Check for Empty Data
st.subheader("Summary Statistics")

if filtered_df.empty:
    # This prevents NaN errors and displays your custom message cleanly
    st.warning("No data available for calculation with the current filter settings.")
else:
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Students", len(filtered_df))
    col2.metric("Average Marks", round(filtered_df["Marks"].mean(), 1))
    col3.metric("Average Attendance", f"{round(filtered_df['Attendance'].mean(), 1)}%")

    # 5. Visualizations (Only drawn if data actually exists)
    st.subheader("Visualizations")

    st.write("Average Marks by Department")
    df_bar = filtered_df.groupby("Department")["Marks"].mean()
    st.bar_chart(df_bar)

    st.write("Semester Distribution")
    df_pie = filtered_df["Semester"].value_counts()
    st.bar_chart(df_pie)  

    st.write("Marks Distribution")
    st.bar_chart(filtered_df["Marks"].value_counts().sort_index())

    st.write("Attendance vs Marks")
    st.scatter_chart(data=filtered_df, x="Attendance", y="Marks")

    # 6. Display Table
    st.subheader("Filtered Data Table")
    st.dataframe(filtered_df)

    # 7. Download Data as CSV
    st.download_button("Download CSV", data=filtered_df.to_csv(index=False), file_name="student_data.csv")
