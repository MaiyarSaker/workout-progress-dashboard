from pathlib import Path
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import plotly.express as px
import numpy as np
from statistics import mean
from PIL import Image

@st.cache_data
def inject_metric_css(*keys):
    sel = lambda suffix: ",\n".join(f".st-key-{k} {suffix}" for k in keys)
    st.markdown(f"""
    <style>
    {sel('[data-testid="stMetric"]')} {{
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        text-align: center;
    }}
    {sel('[data-testid="stMetricValue"]')},
    {sel('[data-testid="stMetricLabel"]')} {{
        justify-content: center;
        width: 100%;
    }}
    {sel('[data-testid="stMetricValue"] > div')} {{
        font-size: 24px;
        white-space: normal;
        overflow: visible;
        text-overflow: clip;
    }}

    {sel('h6')} {{
        min-height: 2lh;      /* hauteur fixe de 2 lignes pour tous les titres */
        padding: 0;
        margin-bottom: 0.5rem;
    }}

    [class*="st-key-metric_pos"] [data-testid="stMetricValue"] > div {{ color: #2ecc71; }}
    [class*="st-key-metric_neg"] [data-testid="stMetricValue"] > div {{ color: #e74c3c; }}
    [class*="st-key-metric_zero"] [data-testid="stMetricValue"] > div {{ color: #ffffff; }}
    
    </style>
    """, unsafe_allow_html=True)

@st.cache_data
def load_data(file_path):
    """
    Load data from an Excel file.

    Creates the e1RM variable.

    Args:
        file_path (str): The path to the Excel file.
        """
    try :
        df = pd.read_excel(file_path).dropna(subset=['Exercice'])
        df = df.apply(lambda col: col.str.strip() if pd.api.types.is_string_dtype(col) else col)

        df['e1RM'] = np.where(df['Exercice'].isin(['Dips lestées', 'Tractions pronation lestées',
                                                   'Tractions suppination lestées','Dips', 'Tractions']),
                                                    ((85 + df['Charge'])*(1+(df['Rep']+df['RIR'])/30)),
                                                    df['Charge']*(1+(df['Rep']+df['RIR'])/30))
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
    nb_seance_week = round(df.groupby(['Semaine', 'Séance'])['Séance'].unique().count() / df['Semaine'].nunique(), 1)
    most_exercise = df['Exercice'].value_counts().idxmax()
    least_exercise = df['Exercice'].value_counts().idxmin()

    return nb_weeks, nb_seance, nb_seance_week, most_exercise, least_exercise

@st.cache_data
def plot_session_frequency(df):
    weekly = df.drop_duplicates(['Semaine','Séance']).groupby('Semaine')['Séance'].count().reset_index()
    fig = px.bar(weekly, x = weekly['Semaine'], y = weekly['Séance'],
                 title='<b>Number of sessions per week</b>', text_auto=True, color_continuous_scale='Viridis')
    
    fig.update_layout(title_font_size=30, xaxis_title="<b>Week</b>", yaxis_title="<b>Number of sessions</b>",
                      xaxis_title_font_size=20, yaxis_title_font_size=20, title_x=0.4)
    
    return fig

@st.cache_data
def plot_exercice_frequency(df):
    """ Plot the frequency of each exercice in the dataset """
    fig = px.bar(df, y=df['Exercice'].sort_values(ascending=False), title = '<b>Exercice frequency</b>')
    fig.update_layout(title_font_size=30, yaxis_title="<b>Exercice</b>", xaxis_title="<b>Frequency</b>",
                      xaxis_title_font_size=20, yaxis_title_font_size=20, title_x=0.4, yaxis={'categoryorder': 'total ascending'})
    return fig

@st.cache_data
def global_weight_evolution(df, shoulders : bool=False, back : bool=False, chest : bool=False,
                            biceps : bool=False,triceps : bool=False, legs : bool=False, plot : bool=False) :
    weight_df = df.copy()
    muscle_list = weight_df['Muscle'].unique()
    weight_values = {}

    list_shoulders = []
    list_back = []
    list_chest = []
    list_biceps = []
    list_triceps = []
    list_legs = []

    for muscle in muscle_list :
        if 'épaules' in muscle or 'Epaules' in muscle :
            list_shoulders.append(muscle)

        if 'Pecs' in muscle :
            list_chest.append(muscle)

        if 'Dos' in muscle :
            list_back.append(muscle)

        if 'Biceps' in muscle :
            list_biceps.append(muscle)

        if 'Triceps' in muscle or 'triceps' in muscle:
            list_triceps.append(muscle)

        if 'Leg' in muscle :
            list_legs.append(muscle)

    weight_group_dict = {
        'Shoulders': list_shoulders,
        'Back': list_back,
        'Chest': list_chest,
        'Biceps': list_biceps,
        'Triceps': list_triceps,
        'Legs': list_legs,
    }

    shoulders_ex_evo = {}
    back_ex_evo = {}
    chest_ex_evo = {}
    biceps_ex_evo = {}
    triceps_ex_evo = {}
    legs_ex_evo = {}

    shoulders_weekly_e1RM = {}
    back_weekly_e1RM = {}
    chest_weekly_e1RM = {}
    biceps_weekly_e1RM = {}
    triceps_weekly_e1RM = {}
    legs_weekly_e1RM = {}

    shoulders_weekly_weight_max = {}
    back_weekly_weight_max = {}
    chest_weekly_weight_max = {}
    biceps_weekly_weight_max = {}
    triceps_weekly_weight_max = {}
    legs_weekly_weight_max = {}

    shoulders_weekly_volume = {}
    back_weekly_volume = {}
    chest_weekly_volume = {}
    biceps_weekly_volume = {}
    triceps_weekly_volume = {}
    legs_weekly_volume = {}

    for list, evo_list, e1RM_list, weight_list, volume_list in zip(weight_group_dict.values(), [shoulders_ex_evo, back_ex_evo, chest_ex_evo, 
                                                      biceps_ex_evo, triceps_ex_evo, legs_ex_evo],
                                                      [shoulders_weekly_e1RM, back_weekly_e1RM, chest_weekly_e1RM,
                                                       biceps_weekly_e1RM, triceps_weekly_e1RM, legs_weekly_e1RM ],
                                                       [shoulders_weekly_weight_max, back_weekly_weight_max, chest_weekly_weight_max, biceps_weekly_weight_max,
                                                        triceps_weekly_weight_max, legs_weekly_weight_max],
                                                       [shoulders_weekly_volume, back_weekly_volume, chest_weekly_volume, biceps_weekly_volume,
                                                        triceps_weekly_volume, legs_weekly_volume]) :

        for muscle in list :

            for exercice in weight_df[weight_df['Muscle'] == muscle]['Exercice'].unique() :

                mask = (weight_df['Muscle'] == muscle) & (weight_df['Exercice'] == exercice)

                e1RM_max_week = weight_df[mask].groupby('Semaine')['e1RM'].max()
                weight_max_week = weight_df[mask].groupby('Semaine')['Charge'].max()
                volume_week = weight_df[mask].groupby('Semaine')['Volume'].sum()

                if (volume_week == 0).all() :
                    volume_week = weight_df[mask].groupby('Semaine')['Rep'].sum()

                e1RM_list[exercice] = e1RM_max_week
                weight_list[exercice] = weight_max_week
                volume_list[exercice] = volume_week

                x = e1RM_max_week.index
                y = e1RM_max_week.values
                coefs = np.polyfit(x,y,1)
                y_pred = np.polyval(coefs,x)
                evolution = 100*(y_pred[-1] - y_pred[0])/y_pred[0] #[0] = first value, [-1] = last value
                evo_list[exercice] = evolution


    shoulders_evo = round(mean(shoulders_ex_evo.values()), 2)
    back_evo = round(mean(back_ex_evo.values()),2)
    chest_evo = round(mean(chest_ex_evo.values()),2)
    biceps_evo = round(mean(biceps_ex_evo.values()),2)
    triceps_evo = round(mean(triceps_ex_evo.values()),2)
    legs_evo = round(mean(legs_ex_evo.values()),2)

    if plot == True :
        fig = px.bar(x=['Shoulders', 'Back', 'Chest', 'Biceps', 'Triceps', 'Legs'], 
                    y = [shoulders_evo, back_evo, chest_evo, biceps_evo, triceps_evo, legs_evo],
                    title='<b>Global Weight Evolution</b>', text_auto=True)
        
        fig.update_layout(title_font_size=30, xaxis_title="<b>Muscle Group</b>", yaxis_title="<b>Weight Evolution (%)</b>",
                        xaxis_title_font_size=20, yaxis_title_font_size=20, title_x=0.4, xaxis={'categoryorder': 'total descending'})
        fig.update_traces(
        textposition="auto",      # "inside", "outside", "auto" ou "none"
        texttemplate="<b>%{y:.1f}%</b>",         # ex. "%{y} reps" ou "%{y:.1f} kg"
        insidetextfont=dict(color="white", size=20),
        insidetextanchor="middle"
        )
        
        return fig

    elif shoulders == True : 
        return shoulders_evo, shoulders_ex_evo, shoulders_weekly_e1RM, shoulders_weekly_weight_max, shoulders_weekly_volume

    elif back == True : 
        return back_evo, back_ex_evo, back_weekly_e1RM, back_weekly_weight_max, back_weekly_volume

    elif chest == True :
        return chest_evo, chest_ex_evo, chest_weekly_e1RM, chest_weekly_weight_max, chest_weekly_volume

    elif biceps == True :
        return biceps_evo, biceps_ex_evo, biceps_weekly_e1RM, biceps_weekly_weight_max, biceps_weekly_volume

    elif triceps == True :
        return triceps_evo, triceps_ex_evo, triceps_weekly_e1RM, triceps_weekly_weight_max, triceps_weekly_volume

    elif legs == True :
        return legs_evo, legs_ex_evo, legs_weekly_e1RM, legs_weekly_weight_max, legs_weekly_volume

@st.cache_data
def plot_specific_exercice(data, exercice, e1RM : bool=False, weight : bool=False, volume : bool=False) :
    metric = ''
    if e1RM :
        metric = 'e1RM'
    elif weight :
        metric = 'Weight'
    elif volume :
        metric = 'Volume'

    if e1RM or weight :   
        fig = px.line(data[exercice], title = f'<b>Max {metric} per week<b>')
        fig.update_layout(title_font_size=20, yaxis_title=f"<b>{metric}</b>", xaxis_title="<b>Week</b>",
                      xaxis_title_font_size=20, yaxis_title_font_size=20, title_x=0.4)

    if volume :
        fig = px.bar(data, x=data[exercice].index, y=data[exercice].values, title = "<b>Volume per week<b>")
        fig.update_layout(title_font_size=20, yaxis_title=f"<b>{metric}</b>", xaxis_title="<b>Week</b>",
                      xaxis_title_font_size=20, yaxis_title_font_size=20, title_x=0.5)
        fig.update_yaxes(range=[0.80*data[exercice].min(), 1.05*data[exercice].max()])
    return fig
