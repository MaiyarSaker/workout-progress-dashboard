from utils import *

# Set page configuration
st.set_page_config(page_title='Workout Program Vizualisation', page_icon=' 💪 ', layout="wide",
                   initial_sidebar_state='expanded', menu_items=None)

st.title('Insights', anchor=None, help=None, icon=' 📈 ', width="stretch",
         text_alignment="left", wrap=True)

data = st.session_state.get('data')
if not data :
    st.warning("Please provide a dataset in the Home Page to visualize insights.")

else :
    df = load_data(data)

# Exercice choice 
st.selectbox('Select Exercise', options, index=0, format_func=special_internal_function, key=None, help=None,
             on_change="rerun", args=None, kwargs=None, *, placeholder=None, disabled=False,
             label_visibility="visible", accept_new_options=False, filter_mode="fuzzy", width="stretch",
             bind=None, persist_state=None)