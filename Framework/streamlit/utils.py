import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import plotly.express as px

@st.cache_data
def load_data(file_path):
    """
    Load data from an Excel file.

    Args:
        file_path (str): The path to the Excel file.
        """
    try :
        df = pd.read_excel(file_path)
        return df
    except Exception as e:
        st.error(f"Error loading data from {file_path}: {e}. Make sure the file exists and is in the correct format.")
        return pd.DataFrame()

@st.cache_data
def compute_global_metrics(df):
    """ Compute global metrics over the dataset :
     - number of weeks in the Program
     - number of seances
     - number of seance per week
     - Most reccurent exercice
     - Least recurrent exercice """
    
    nb_weeks = df['Semaine'].nunique()
    nb_seance = df['Séance'].count()
    nb_seance_week = df.groupby(['Semaine', 'Séance'])['Séance'].unique().count() / df['Semaine'].nunique()
    most_exercise = df['Exercice'].value_counts().idxmax()
    least_exercise = df['Exercice'].value_counts().idxmin()

    return nb_weeks, nb_seance, nb_seance_week, most_exercise, least_exercise

@st.cache_data
def plot_exercice_frequency(df):
    """ Plot the frequency of each exercice in the dataset """
    fig = px.bar(df, x='Exercice', title = '<b>Exercice frequency</b>')
    fig.update_layout(title_x=0.5, xaxis_title="<b>Exercice</b>", yaxis_title="<b>Frequency</b>")
    return fig