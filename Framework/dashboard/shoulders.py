from utils import *

# Image directory
IMG_DIR = Path(__file__).parent / "images"

img = Image.open(IMG_DIR / "shoulders2.jpg")
w, h = img.size
banner_h = int(w / 3.5)            # bandeau 4 fois plus large que haut
top = (h - banner_h) // 2          # on garde la partie centrale
banner = img.crop((0, top, w, top + banner_h))

st.title('Shoulders', anchor=None, help=None, width="stretch",
         text_alignment="center", wrap=True)

st.image(banner, width="stretch")

# Data input section
data = st.session_state.get('data')
if not data :
    st.warning("Please provide a dataset in the Home Page to visualize insights.")
    st.stop()

df = load_data(data)

evo, values = global_weight_evolution(df, shoulders=True)
exercices = list(values)

with st.container(key="shoulder_insight"):
    cols = st.columns(len(values) + 1, vertical_alignment="bottom")

    with cols[0] :
        st.markdown('###### **Global Weight Evolution**', width='stretch', text_alignment="center")
        st.metric("", f"{round(evo,1)} %", icon='',
                  label_visibility="collapsed", border=True, width="stretch", height="content")

    for col, (ex_name, ex_value) in zip(range(1,len(cols)), values.items()) :
        
        sign = ""

        if round(ex_value,2) == 0.0 :
            sign = 'zero'

        elif ex_value > 0 :
            sign = 'pos'

        else :
            sign = 'neg'

        with cols[col] :
            with st.container(key=f"metric_{sign}_{col}"):
                st.markdown(f'###### {ex_name}', width='stretch', text_alignment="center")
                st.metric("", f"{round(ex_value,1)} %", icon='',
                      label_visibility="collapsed", border=True, width="stretch", height="content")