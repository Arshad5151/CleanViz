import streamlit as st
import pandas as pd
import numpy as np
import openpyxl
import plotly.express as px
import plotly.graph_objects as go
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.impute import KNNImputer
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
from io import BytesIO

#DASHBOARD---
st.title("CleanViz - Data Cleaning and Visualization")
st.write("Upload your Dataset to Clean and Visualise")

#FILE UPLOAD:
uploaded_file = st.file_uploader("Upload your Dataset or File", type= [".csv",".xlsx"])
if uploaded_file is not None:
    st.success("File uploaded Successfully!")
    if uploaded_file.name.lower().endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)
    st.subheader("Original Dataset")
    st.dataframe(df) 
    st.subheader("Dataset Overview")
    st.write("Total Rows:", df.shape[0])
    st.write("Total Columns:", df.shape[1])
    st.write("Total Missing Values:",df.isnull().sum().sum()) 
    st.write("Total Duplicate Rows:", df.duplicated().sum())
    st.subheader("Missing Value Analysis")
    st.dataframe(df.isnull().sum())
    st.subheader("Duplicate Rows Analysis")
    st.dataframe(df[df.duplicated()])

#DATA CLEANING PART:
    st.subheader("Data Cleaning")
    cleaned_df = df.copy()
    #DUPLICATE ROWS REMOVING
    if st.checkbox("Remove Duplicate Rows"):
        cleaned_df = cleaned_df.drop_duplicates()
        st.success(f"{len(df) - len(cleaned_df)} Duplicate Rows Removed Successfully!")

    # MISSING VALUES HANDELING:
    st.subheader("Handle Missing Values")
    method = st.selectbox("Select the Missing Value Handling Method",["None", "Mean", "Median", "Mode", "KNN Imputer", "Drop Rows"])
    numeric_cols = cleaned_df.select_dtypes(include= "number").columns
    selected_cols =st.multiselect("Select Numerical Columns",numeric_cols)