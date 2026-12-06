import pickle
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st


# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Recommend Apartments",
    page_icon="🏢",
    layout="wide",
)

# Read the shared theme selected from the main application's sidebar.
# Do not create a separate theme toggle on this page.
if "site_dark_mode" not in st.session_state:
    st.session_state.site_dark_mode = True

is_dark = st.session_state.site_dark_mode

# Match the forest-green palette used by home.py.
BG = "#101A16" if is_dark else "#F6F8F6"
PANEL = "#1B2922" if is_dark else "#FFFFFF"
TEXT = "#EDF5F0" if is_dark else "#173D32"
MUTED = "#ACBFB3" if is_dark else "#5D7065"
BORDER = "#34473B" if is_dark else "#DDE8DF"
ACCENT = "#75D7AA" if is_dark else "#267653"
SOFT = "#24392D" if is_dark else "#E9F4EC"

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"], [data-testid="stApp"] {{
    font-family: 'DM Sans', sans-serif;
}}

[data-testid="stApp"],
[data-testid="stMain"],
[data-testid="stAppViewContainer"] {{
    background: {BG} !important;
    color: {TEXT} !important;
}}

[data-testid="stMainBlockContainer"] {{
    max-width: 1200px;
    padding-top: 2.2rem;
    padding-bottom: 3rem;
}}

[data-testid="stHeader"] {{
    background: {BG} !important;
}}

[data-testid="stSidebar"] {{
    background: {PANEL} !important;
    border-right: 1px solid {BORDER};
}}

h1, h2, h3, h4, p, label,
[data-testid="stMarkdownContainer"],
[data-testid="stWidgetLabel"] p {{
    color: {TEXT} !important;
}}

[data-testid="stCaptionContainer"],
.stCaption {{
    color: {MUTED} !important;
}}

[data-testid="stVerticalBlockBorderWrapper"] {{
    background: {PANEL};
    border: 1px solid {BORDER};
    border-radius: 14px;
}}

[data-testid="stMetric"] {{
    background: {PANEL};
    border: 1px solid {BORDER};
    border-radius: 12px;
    padding: 14px;
}}

[data-testid="stMetricLabel"],
[data-testid="stMetricValue"],
[data-testid="stMetricDelta"] {{
    color: {TEXT} !important;
}}

div[data-baseweb="select"] > div,
div[data-testid="stNumberInput"] input {{
    background: {PANEL} !important;
    color: {TEXT} !important;
    border-color: {BORDER} !important;
    border-radius: 9px;
}}

div[data-baseweb="select"] input {{
    color: {TEXT} !important;
}}

div[data-baseweb="popover"],
div[role="listbox"],
div[role="option"] {{
    background: {PANEL} !important;
    color: {TEXT} !important;
}}

div.stButton > button,
[data-testid="stButton"] button {{
    background: #267653 !important;
    color: #FFFFFF !important;
    border: 1px solid #267653 !important;
    border-radius: 10px;
    min-height: 44px;
    font-weight: 700;
    transition: 0.2s ease;
}}

div.stButton > button:hover,
[data-testid="stButton"] button:hover {{
    background: #348D67 !important;
    border-color: #348D67 !important;
    color: #FFFFFF !important;
}}

details {{
    background: {PANEL} !important;
    border: 1px solid {BORDER} !important;
    border-radius: 10px !important;
}}

details summary {{
    color: {TEXT} !important;
}}

[data-testid="stDataFrame"],
[data-testid="stTable"] {{
    border: 1px solid {BORDER};
    border-radius: 10px;
}}

[data-testid="stAlert"] {{
    background: {PANEL};
    color: {TEXT};
    border: 1px solid {BORDER};
}}

hr {{
    border-color: {BORDER} !important;
}}

.section-label {{
    color: {ACCENT};
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.6px;
    text-transform: uppercase;
}}

.section-description {{
    color: {MUTED};
    font-size: 14px;
}}
</style>
""", unsafe_allow_html=True)

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


# ============================================================
# 2. LOAD DATA
# ============================================================

@st.cache_resource
def load_recommender_data():
    """Load the distance dataframe and similarity matrices once."""

    with open(DATA_DIR / "location_df.pkl", "rb") as file:
        location_df = pickle.load(file)

    with open(DATA_DIR / "cosine_sim1.pkl", "rb") as file:
        cosine_sim1 = np.asarray(pickle.load(file), dtype=float)

    with open(DATA_DIR / "cosine_sim2.pkl", "rb") as file:
        cosine_sim2 = np.asarray(pickle.load(file), dtype=float)

    with open(DATA_DIR / "cosine_sim3.pkl", "rb") as file:
        cosine_sim3 = np.asarray(pickle.load(file), dtype=float)

    if not isinstance(location_df, pd.DataFrame):
        raise TypeError("location_distance.pkl must contain a pandas DataFrame.")

    if not location_df.index.is_unique:
        raise ValueError("Property names in location_distance.pkl must be unique.")

    expected_shape = (len(location_df), len(location_df))

    for matrix_name, matrix in [
        ("cosine_sim1", cosine_sim1),
        ("cosine_sim2", cosine_sim2),
        ("cosine_sim3", cosine_sim3),
    ]:
        if matrix.shape != expected_shape:
            raise ValueError(
                f"{matrix_name} has shape {matrix.shape}; "
                f"expected {expected_shape} based on location_distance.pkl."
            )

    # Keep the same weights as the original implementation.
    combined_similarity = (
        0.5 * cosine_sim1
        + 0.8 * cosine_sim2
        + 1.0 * cosine_sim3
    )

    return location_df, combined_similarity


try:
    location_df, cosine_sim_matrix = load_recommender_data()
except Exception as error:
    st.error(f"Could not load recommendation data: {error}")
    st.info(
        "Check that the datasets folder is beside this Python file "
        "and contains the four required pickle files."
    )
    st.stop()


# ============================================================
# 3. RECOMMENDATION FUNCTION
# ============================================================

def recommend_properties_with_scores(property_name, top_n=5):
    """
    Return the top_n most similar properties for the selected property.

    Uses the original weighted similarity formula and excludes the
    selected property from its own recommendations.
    """

    if property_name not in location_df.index:
        raise ValueError(f"Property not found: {property_name}")

    if not isinstance(top_n, int) or top_n < 1:
        raise ValueError("top_n must be a positive integer.")

    property_index = location_df.index.get_loc(property_name)
    similarity_scores = cosine_sim_matrix[property_index].copy()

    # Exclude the selected property itself.
    similarity_scores[property_index] = -np.inf

    # Ignore invalid similarity values.
    similarity_scores[~np.isfinite(similarity_scores)] = -np.inf

    # Sort in descending order without sorting Python tuples.
    sorted_indices = np.argsort(similarity_scores)[::-1]
    valid_indices = sorted_indices[
        np.isfinite(similarity_scores[sorted_indices])
    ]
    top_indices = valid_indices[:top_n]

    recommendations_df = pd.DataFrame({
        "PropertyName": location_df.index.take(top_indices),
        "SimilarityScore": similarity_scores[top_indices],
    })

    recommendations_df["SimilarityScore"] = (
        recommendations_df["SimilarityScore"].round(4)
    )

    recommendations_df.index = range(1, len(recommendations_df) + 1)
    recommendations_df.index.name = "Rank"

    return recommendations_df


# ============================================================
# 4. PAGE INTRODUCTION
# ============================================================

st.title("Apartment Recommendations")
st.caption(
    "Explore properties near a selected location and find apartments "
    "similar to a property you choose."
)

st.divider()


# ============================================================
# 5. LOCATION-BASED PROPERTY SEARCH
# ============================================================

st.subheader("1. Find properties near a location")
st.write(
    "Choose a location and a search radius to see properties "
    "within that distance."
)

location_col, radius_col = st.columns([2, 1])

with location_col:
    selected_location = st.selectbox(
        "Location",
        options=sorted(location_df.columns.tolist()),
        key="recommend_location",
    )

with radius_col:
    radius_km = st.number_input(
        "Radius (kilometres)",
        min_value=0.1,
        step=0.5,
        value=1.0,
        key="recommend_radius",
    )

search_clicked = st.button(
    "Search nearby properties",
    type="primary",
    use_container_width=True,
)

if search_clicked:
    distances = pd.to_numeric(
        location_df[selected_location],
        errors="coerce",
    )

    nearby_properties = (
        distances[
            distances.notna()
            & np.isfinite(distances)
            & (distances >= 0)
            & (distances < radius_km * 1000)
        ]
        .sort_values()
    )

    st.session_state["nearby_properties_result"] = nearby_properties
    st.session_state["nearby_search_location"] = selected_location
    st.session_state["nearby_search_radius"] = radius_km


nearby_properties = st.session_state.get("nearby_properties_result")

if nearby_properties is not None:
    st.divider()
    st.subheader("Nearby properties")

    if nearby_properties.empty:
        st.warning(
            "No properties were found within the selected radius. "
            "Try a larger radius or another location."
        )
    else:
        result_df = pd.DataFrame({
            "PropertyName": nearby_properties.index,
            "Distance (km)": (nearby_properties.values / 1000).round(3),
        })

        st.caption(
            f"{len(result_df)} properties found near "
            f"{st.session_state['nearby_search_location']} "
            f"within {st.session_state['nearby_search_radius']:g} km."
        )

        st.dataframe(
            result_df,
            use_container_width=True,
            hide_index=True,
        )


# ============================================================
# 6. SIMILAR PROPERTY RECOMMENDATIONS
# ============================================================

st.divider()
st.subheader("2. Find similar apartments")
st.write(
    "Select a property to find the most similar properties "
    "using the combined similarity scores."
)

selected_property = st.selectbox(
    "Select an apartment",
    options=sorted(location_df.index.tolist()),
    key="recommend_selected_property",
)

top_n = st.number_input(
    "Number of recommendations",
    min_value=1,
    max_value=max(1, len(location_df) - 1),
    value=min(5, max(1, len(location_df) - 1)),
    step=1,
)

if st.button(
    "Recommend similar apartments",
    type="primary",
    use_container_width=True,
):
    if len(location_df) < 2:
        st.warning("At least two properties are required for recommendations.")
    else:
        recommendations_df = recommend_properties_with_scores(
            selected_property,
            top_n=int(top_n),
        )

        st.session_state["apartment_recommendations"] = recommendations_df
        st.session_state["apartment_recommendation_source"] = selected_property


recommendations_df = st.session_state.get("apartment_recommendations")
recommendation_source = st.session_state.get(
    "apartment_recommendation_source"
)

if recommendations_df is not None:
    # Only show stored results for the property for which they were generated.
    if recommendation_source == selected_property:
        st.divider()
        st.subheader("Recommended apartments")
        st.caption(f"Properties similar to: {selected_property}")

        if recommendations_df.empty:
            st.info("No valid similarity scores were found for this property.")
        else:
            st.dataframe(
                recommendations_df,
                use_container_width=True,
            )
