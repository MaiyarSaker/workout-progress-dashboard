from utils import *

# Image directory
IMG_DIR = Path(__file__).parent / "images"

img = Image.open(IMG_DIR / "shoulders2.jpg")
w, h = img.size
banner_h = int(w / 3.5)              # bandeau 4 fois plus large que haut
top = (h - banner_h) // 2          # on garde la partie centrale
banner = img.crop((0, top, w, top + banner_h))

# Set page configuration
st.set_page_config(page_title='Workout Program Vizualisation', page_icon=' 💪 ', layout="wide",
                   initial_sidebar_state='expanded', menu_items=None)

st.title('Shoulders', anchor=None, help=None, icon=' 📈 ', width="stretch",
         text_alignment="left", wrap=True)

st.image(banner, width="stretch")

# Data input section
data = st.session_state.get('data')
if not data :
    st.warning("Please provide a dataset in the Home Page to visualize insights.")


    