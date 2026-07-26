# import packages
import string
import streamlit as st
import pandas as pd
import re
import os
import plotly.express as px

def clean_text(text):
    """
    Cleans the input text by removing punctuation, converting to lowercase, and stripping whitespace.

    Args:
        text (str): The input text to clean.

    Returns:
        str: The cleaned text.
    """
    # Remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))
    # Convert to lowercase
    text = text.lower()
    # Strip leading and trailing whitespace
    text = text.strip()
    return text

# Helper function to get dataset path
def get_dataset_path():
    # Get the current script directory
    current_dir = os.path.dirname(os.path.abspath(__file__))
    # Construct the path to the CSV file
    csv_path = os.path.join(current_dir, "data", "customer_reviews.csv")
    # st.write(f"Constructed CSV path: {csv_path}")
    return csv_path


st.title("Hello, GenAI!")
st.write("This is your GenAI-powered data processing app.")

#Layout two buttons side by side
col1, col2 = st.columns(2)
with col1:
        if st.button("Load Dataset"):
            try:
                # Load the dataset
                csv_path = get_dataset_path()
                df = pd.read_csv(csv_path)
                st.session_state["df"] = df  # Store the dataframe in session state
                st.success("Dataset loaded successfully!")
            except FileNotFoundError:
                 st.error("Dataset file not found. Please check the path and try again.")
with col2:
   if st.button("🧹 Process Data"):
        if "df" in st.session_state:
            st.session_state["df"]["CLEANED_SUMMARY"] = st.session_state["df"]["SUMMARY"].apply(clean_text)
            st.success("Reviews parsed and cleaned!")
        else:
            st.warning("Please ingest the dataset first.")

# Display the dataset if it exists
if "df" in st.session_state:
    # Product filter dropdown
    st.subheader("🔍 Filter by Product")
    product = st.selectbox("Choose a product", ["All Products"] + list(st.session_state["df"]["PRODUCT"].unique()))
    st.subheader(f"📁 Reviews for {product}")

    if product != "All Products":
        filtered_df = st.session_state["df"][st.session_state["df"]["PRODUCT"] == product]
    else:
        filtered_df = st.session_state["df"]
    st.dataframe(filtered_df)

    st.subheader("Sentiment Score by Product")
    grouped = st.session_state["df"].groupby("PRODUCT")["SENTIMENT_SCORE"].mean()
    st.bar_chart(grouped)

    fig = px.histogram(
        filtered_df, 
        x="SENTIMENT_SCORE", nbins=20, 
        title="Sentiment Score Distribution",
        labels={"SENTIMENT_SCORE": "Sentiment Score", "count": "Number of Reviews"}

    )
    fig.update_layout(
        xaxis_title="Sentiment Score",
        yaxis_title="Number of Reviews",
        showlegend=False
            )
    st.plotly_chart(fig,use_container_width=True)    