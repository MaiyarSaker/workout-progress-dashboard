from utils import *

# Set page configuration
st.set_page_config(page_title='Workout Program Vizualisation', page_icon=' 💪 ', layout="wide",
                   initial_sidebar_state='expanded', menu_items=None)

st.title('Workout Program Vizualisation', anchor=None, help=None, width="stretch",
         text_alignment="center", wrap=True)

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
    data = str(Path(__file__).resolve().parents[2] / "data" / "Recomp_stats.xlsx")

else :
    data = st.text_input("Enter your workout data (EXCEL format):") 

data = data.strip().strip('\u202a\u202b\u202c\u200e\u200f').strip('"\'') 
st.session_state['data'] = data

if data :

    st.header("Your Workout Data :", divider = "grey")

    nb_rows = 10
    pixels_per_row = 37.5
    total_height = int(nb_rows * pixels_per_row)

    df = load_data(data)
    st.dataframe(data=df, width="stretch", height=total_height, hide_index=None,
            column_order=None, column_config=None, key=None, on_select="rerun", selection_mode="multi-row",
            selection_default=None, row_height=None, placeholder=None, lazy=None)

    nb_weeks, nb_seance, nb_seance_week, most_exercice, least_exercice = compute_global_metrics(df)

    with st.container(key="metric_exo"):

        col1, col2, col3, col4, col5 = st.columns(5) 

        metric_dict = {
            "Number of Weeks": nb_weeks,
            "Number of Sessions": nb_seance,
            "Number of Sessions per Week": nb_seance_week,
            ":green[Most Common Exercise]": most_exercice,
            ":red[Least Common Exercise]": least_exercice
        }

        cols = [col1, col2, col3, col4, col5]

        for col, (label, value) in zip(cols, metric_dict.items()):

            with col :

                st.markdown('###### **' + label + '**', width='auto', text_alignment="center")
                st.metric(label, value, icon='',
                label_visibility="collapsed", border=True, width="stretch", height="content")

    with st.container(key="session_weight_exo"):
        col1, col2 = st.columns(2)
        with col1 :
            fig = plot_session_frequency(df)
            st.plotly_chart(fig)

        with col2 :
            fig = global_weight_evolution(df, plot=True)
            st.plotly_chart(fig)

    with st.container(key="exercice_frequency_exo"):
        
        fig = plot_exercice_frequency(df)
        st.plotly_chart(fig, height = 750)


