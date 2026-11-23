from utils import *

# Data input section
data = st.session_state.get('data')
if not data :
    st.warning("Please provide a dataset in the Home Page to visualize insights.")
    st.stop()

df = load_data(data)

global_evo, evo_values, e1RM_values, weight_values, volume_values = global_weight_evolution(df, shoulders=True)

list_ex = list(evo_values)

st.subheader("Choose a specific exercice :", divider="gray", anchor=False)
selected_ex = st.selectbox("", list_ex)

st.subheader(selected_ex, divider="gray", anchor=False, text_alignment='center')

col1, col2 = st.columns(2)
with col1 :
    fig = plot_specific_exercice(e1RM_values, selected_ex, e1RM=True)
    st.plotly_chart(fig, height = 500)

with col2 :
    fig = plot_specific_exercice(weight_values, selected_ex, weight=True)
    st.plotly_chart(fig, height = 500)

fig = plot_specific_exercice(volume_values, selected_ex, volume=True)
st.plotly_chart(fig, height = 500)
