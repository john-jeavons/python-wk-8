import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Load the sample data
data = pd.read_csv('/Users/myair2015/Desktop/Projects/PDAs/wk-8-python/sample -metadata.csv')

# Ensure 'publish_time' is datetime and create 'year' column
data['publish_time'] = pd.to_datetime(data['publish_time'], errors='coerce')
data['year'] = data['publish_time'].dt.year

# Set up the layout
st.title("COVID-19 Research Papers Analysis")
st.write("This application provides insights into COVID-19 research papers, including publication trends and sources.")

# Interactive widgets (only one slider, with a unique key)
year_range = st.slider(
    "Select Year Range",
    min_value=int(data['year'].min()),
    max_value=int(data['year'].max()),
    value=(int(data['year'].min()), int(data['year'].max())),
    key="year_slider"
)
source_selection = st.selectbox("Select Source", options=data['source_x'].unique())

# Filter data based on user input
filtered_data = data[
    (data['year'] >= year_range[0]) & (data['year'] <= year_range[1]) & (data['source_x'] == source_selection)
]

# Display a sample of the data
st.subheader("Sample Data")
st.write(filtered_data.sample(10))

# Visualization: Distribution of paper counts by source
source_counts = filtered_data['source_x'].value_counts()
plt.figure(figsize=(8, 5))
source_counts.plot(kind='bar')
plt.xlabel('Source')
plt.ylabel('Number of Papers')
plt.title('Distribution of Paper Counts by Source')
plt.tight_layout()
st.pyplot(plt)