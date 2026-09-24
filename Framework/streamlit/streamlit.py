import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import plotly.express as px

# Set page configuration
st.set_page_config(page_title='Workout Program Vizualisation', page_icon=' 💪 ', layout="wide",
                   initial_sidebar_state='expanded', menu_items=None)

st.title('Workout Program Vizualisation', anchor=None, help=None, icon='💪', width="stretch",
         text_alignment="left", wrap=True)

#set custom CSS for metrics
st.markdown("""
<style>
.st-key-metric_exo [data-testid="stMetric"] {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
}
.st-key-metric_exo [data-testid="stMetricValue"],
.st-key-metric_exo [data-testid="stMetricLabel"] {
    justify-content: center;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

# data cleaning
data = st.text_input("Enter your workout data (EXCEL format):")

if data :

    st.header("Your Workout Data :")

    nb_rows = 10
    pixels_per_row = 37.5
    total_height = int(nb_rows * pixels_per_row)

    df = pd.read_excel(data)
    st.dataframe(data=df, width="stretch", height=total_height, hide_index=None,
            column_order=None, column_config=None, key=None, on_select="rerun", selection_mode="multi-row",
            selection_default=None, row_height=None, placeholder=None, lazy=None)

    max_exercise = df['Exercice'].value_counts().idxmax()
    max_exercice_count = df['Exercice'].value_counts().max()

    col1, col2, col3 = st.columns(3)

with st.container(key="metric_exo"):
    
    col1, col2, col3 = st.columns(3)
    
    with col1:

        st.markdown('### :green[**Most Common Exercise**]', width='auto', text_alignment="center")
        st.metric('Most Common Exercise', max_exercise, icon='📈',
                label_visibility="collapsed", border=True, width="stretch", height="content")
        
    with col2:
        st.markdown('### :green[**Number of series**]', width='auto', text_alignment="center")
        st.metric('Number of series', max_exercice_count, icon=' 📈 ',
                  label_visibility="collapsed", border=True, width="stretch", height="content")