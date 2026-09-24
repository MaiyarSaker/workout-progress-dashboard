import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import plotly.express as px

# Set page configuration
st.set_page_config(page_title='Workout Program Vizualisation', page_icon=' 💪 ', layout="wide",
                   initial_sidebar_state='expanded', menu_items=None)

st.title('Workout Program Vizualisation', anchor=None, help=None, icon='💪', width="stretch",
         text_alignment="left", wrap=True)

# data cleaning
data = st.text_input("Enter your workout data (EXCEL format):")

if data :

    nb_rows = 16
    pixels_per_row = 37.5
    total_height = int(nb_rows * pixels_per_row)

    df = pd.read_excel(data)
    st.dataframe(data=df, width="stretch", height=total_height, hide_index=None,
            column_order=None, column_config=None, key=None, on_select="rerun", selection_mode="multi-row",
            selection_default=None, row_height=None, placeholder=None, lazy=None)