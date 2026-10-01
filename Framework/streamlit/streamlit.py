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
.st-key-metric_exo [data-testid="stMetricValue"],
.st-key-metric_exo [data-testid="stMetricValue"] > div {
    font-size: 24px;
    white-space: normal;
    overflow: visible;
    text-overflow: clip;
}
</style>
""", unsafe_allow_html=True)

#Data input section

data_options = ['Maiyar Dataset', 'Other Dataset']
data_radio = st.radio('Whose dataset is it?', data_options, horizontal=True,
                      key="data_radio")

if data_radio == 'Maiyar Dataset':
    data = r"C:\Users\maiya\projets\Muscu\data\Recomp_stats.xlsx"

else :
    data = st.text_input("Enter your workout data (EXCEL format):") 

data = data.strip().strip('\u202a\u202b\u202c\u200e\u200f').strip('"\'') 

if data :

    st.header("Your Workout Data :")

    nb_rows = 10
    pixels_per_row = 37.5
    total_height = int(nb_rows * pixels_per_row)

    df = pd.read_excel(data)
    st.dataframe(data=df, width="stretch", height=total_height, hide_index=None,
            column_order=None, column_config=None, key=None, on_select="rerun", selection_mode="multi-row",
            selection_default=None, row_height=None, placeholder=None, lazy=None)

    nb_weeks = df['Semaine'].nunique()
    nb_seance = df['Séance'].count()
    nb_seance_week = df.groupby(['Semaine', 'Séance'])['Séance'].unique().count() / df['Semaine'].nunique()
    most_exercise = df['Exercice'].value_counts().idxmax()
    least_exercise = df['Exercice'].value_counts().idxmin()
    #max_exercice_count = df['Exercice'].value_counts().max()

    col1, col2, col3 = st.columns(3)

with st.container(key="metric_exo"):

    col1, col2, col3, col4, col5 = st.columns(5) 

    metric_dict = {
        "Number of Weeks": nb_weeks,
        "Number of Sessions": nb_seance,
        "Number of Sessions per Week": nb_seance_week,
        ":green[Most Common Exercise]": most_exercise,
        ":red[Least Common Exercise]": least_exercise
    }

    cols = [col1, col2, col3, col4, col5]

    for col, (label, value) in zip(cols, metric_dict.items()):

        with col :

            st.markdown('###### **' + label + '**', width='auto', text_alignment="center")
            st.metric(label, value, icon='',
            label_visibility="collapsed", border=True, width="stretch", height="content")