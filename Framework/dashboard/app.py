from utils import *
home = st.Page("Home.py", title="Home")

pages = {
    "": [home],
    "Shoulders": [
        st.Page("shoulders.py", title="Global insight"),
        st.Page("shoulders_selection.py", title="Specific exercice"),
    ],
    "Back": [
        st.Page("back.py", title="Global insight"),
        st.Page("back_selection.py", title="Specific exercice"),
    ],
    "Chest": [
        st.Page("chest.py", title="Global insight"),
        st.Page("chest_selection.py", title="Specific exercice"),
    ],
    "Biceps": [
        st.Page("biceps.py", title="Global insight"),
        st.Page("biceps_selection.py", title="Specific exercice"),
    ],
    "Triceps": [
        st.Page("triceps.py", title="Global insight"),
        st.Page("triceps_selection.py", title="Specific exercice"),
    ],
    "Legs": [
        st.Page("legs.py", title="Global insight"),
        st.Page("legs_selection.py", title="Specific exercice"),
    ],
}

pg = st.navigation(pages, position='top')
pg.run()