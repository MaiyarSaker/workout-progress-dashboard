from utils import *

# Set page configuration
st.set_page_config(page_title='Workout Program Vizualisation', page_icon=' 💪 ', layout="wide",
                   initial_sidebar_state='expanded', menu_items=None)

st.title('Insights', anchor=None, help=None, icon=' 📈 ', width="stretch",
         text_alignment="left", wrap=True)

# Data input section
data = st.session_state.get('data')
if not data :
    st.warning("Please provide a dataset in the Home Page to visualize insights.")


    