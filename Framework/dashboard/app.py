from utils import *
st.html("""
<style>
/* Home + titres de section (Shoulders, Back, ...) */
[data-testid="stTopNavLink"],
[data-testid="stTopNavSection"] {
    padding: 0.5rem 1rem;
    border-radius: 0.6rem;
}
[data-testid="stTopNavLink"] *,
[data-testid="stTopNavSection"] * {
    font-size: 1.15rem !important;
    font-weight: 600;
}

/* Survol */
[data-testid="stTopNavLink"]:hover,
[data-testid="stTopNavSection"]:hover {
    background-color: rgba(255, 75, 75, 0.15);
}

/* Pages dans les menus déroulants (Global insight / Specific exercice) */
[data-testid="stTopNavDropdownLink"] * {
    font-size: 1.05rem !important;
}
</style>
""")

home = st.Page("Home.py", title="Home", icon=":material/home:")

inject_metric_css("metric_exo", "shoulder_insight", "back_insight", "biceps_insight",
                  "chest_insight", "triceps_insight", "legs_insight")

pages = {
    "": [home],
    "Shoulders": [
        st.Page("shoulders.py", title="Global insight", icon=":material/insights:"),
         st.Page("shoulders_selection.py", title="Specific exercice", icon=":material/fitness_center:"),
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