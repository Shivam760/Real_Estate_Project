# # import streamlit as st
# # import pickle
# # import numpy as np
# # import pandas as pd
# # from pathlib import Path
# #
# #
# # # ============================================================
# # # 1. PAGE CONFIGURATION
# # # ============================================================
# #
# # st.set_page_config(
# #     page_title="Gurgaon Property Price Predictor",
# #     page_icon="🏠",
# #     layout="wide",
# #     initial_sidebar_state="collapsed"
# # )
# #
# # PROJECT_ROOT = Path(__file__).resolve().parents[2]
# #
# # DATA_PATH = PROJECT_ROOT / "apps" / "df.pkl"
# # MODEL_PATH = PROJECT_ROOT / "models" / "pipeline.pkl"
# #
# #
# # # ============================================================
# # # 3. LOAD DATA AND MODEL
# # # ============================================================
# #
# # @st.cache_data
# # def load_dataframe():
# #     with open(DATA_PATH, "rb") as file:
# #         return pickle.load(file)
# #
# #
# # @st.cache_resource
# # def load_pipeline():
# #     with open(MODEL_PATH, "rb") as file:
# #         return pickle.load(file)
# #
# #
# # try:
# #     df = load_dataframe()
# #     pipeline = load_pipeline()
# #
# # except Exception as e:
# #     st.error(f"Unable to load the property data or model: {e}")
# #     st.stop()
# #
# #
# # # ============================================================
# # # 4. HEADER
# # # ============================================================
# #
# # st.title("🏠 Gurgaon Property Price Predictor")
# #
# # st.write(
# #     "Estimate a property's price using its location, size, "
# #     "amenities, furnishing and other characteristics."
# # )
# #
# # st.divider()
# #
# #
# # # ============================================================
# # # 5. PROPERTY DETAILS
# # # ============================================================
# #
# # st.subheader("🏢 Property Details")
# #
# # col1, col2, col3 = st.columns(3)
# #
# # with col1:
# #     property_type = st.selectbox(
# #         "Property Type",
# #         ["flat", "house"]
# #     )
# #
# # with col2:
# #     sector = st.selectbox(
# #         "Sector",
# #         sorted(df["sector"].dropna().unique().tolist())
# #     )
# #
# # with col3:
# #     bedrooms = float(
# #         st.selectbox(
# #             "Number of Bedrooms",
# #             sorted(df["bedRoom"].dropna().unique().tolist())
# #         )
# #     )
# #
# #
# # col1, col2, col3 = st.columns(3)
# #
# # with col1:
# #     bathroom = float(
# #         st.selectbox(
# #             "Number of Bathrooms",
# #             sorted(df["bathroom"].dropna().unique().tolist())
# #         )
# #     )
# #
# # with col2:
# #     balcony = st.selectbox(
# #         "Balconies",
# #         sorted(df["balcony"].dropna().unique().tolist())
# #     )
# #
# # with col3:
# #     property_age = st.selectbox(
# #         "Property Age",
# #         sorted(df["agePossession"].dropna().unique().tolist())
# #     )
# #
# #
# # # ============================================================
# # # 6. AREA AND AMENITIES
# # # ============================================================
# #
# # st.divider()
# # st.subheader("📐 Area & Amenities")
# #
# # col1, col2, col3 = st.columns(3)
# #
# # with col1:
# #     built_up_area = st.number_input(
# #         "Built-up Area (sqft)",
# #         min_value=100.0,
# #         value=1000.0,
# #         step=50.0
# #     )
# #
# # with col2:
# #     servant_room = st.selectbox(
# #         "Servant Room",
# #         options=[0.0, 1.0],
# #         format_func=lambda x: "Yes" if x == 1.0 else "No"
# #     )
# #
# # with col3:
# #     store_room = st.selectbox(
# #         "Store Room",
# #         options=[0.0, 1.0],
# #         format_func=lambda x: "Yes" if x == 1.0 else "No"
# #     )
# #
# #
# # # ============================================================
# # # 7. ADDITIONAL PROPERTY FEATURES
# # # ============================================================
# #
# # st.divider()
# # st.subheader("✨ Additional Features")
# #
# # col1, col2, col3 = st.columns(3)
# #
# # with col1:
# #     furnishing_type = st.selectbox(
# #         "Furnishing Type",
# #         sorted(df["furnishing_type"].dropna().unique().tolist())
# #     )
# #
# # with col2:
# #     luxury_category = st.selectbox(
# #         "Luxury Category",
# #         sorted(df["luxury_category"].dropna().unique().tolist())
# #     )
# #
# # with col3:
# #     floor_category = st.selectbox(
# #         "Floor Category",
# #         sorted(df["floor_category"].dropna().unique().tolist())
# #     )
# #
# #
# # # ============================================================
# # # 8. PREDICTION
# # # ============================================================
# #
# # st.divider()
# #
# # _, button_col, _ = st.columns([1, 2, 1])
# #
# # with button_col:
# #     predict_button = st.button(
# #         "🔮 Predict Property Price",
# #         type="primary",
# #         use_container_width=True
# #     )
# #
# #
# # if predict_button:
# #
# #     if built_up_area <= 0:
# #         st.warning("Please enter a valid built-up area.")
# #         st.stop()
# #
# #     # --------------------------------------------------------
# #     # Prepare input data
# #     # --------------------------------------------------------
# #
# #     data = [[
# #         property_type,
# #         sector,
# #         bedrooms,
# #         bathroom,
# #         balcony,
# #         property_age,
# #         built_up_area,
# #         servant_room,
# #         store_room,
# #         furnishing_type,
# #         luxury_category,
# #         floor_category
# #     ]]
# #
# #     columns = [
# #         "property_type",
# #         "sector",
# #         "bedRoom",
# #         "bathroom",
# #         "balcony",
# #         "agePossession",
# #         "built_up_area",
# #         "servant room",
# #         "store room",
# #         "furnishing_type",
# #         "luxury_category",
# #         "floor_category"
# #     ]
# #
# #     one_df = pd.DataFrame(data, columns=columns)
# #
# #     # --------------------------------------------------------
# #     # Predict property price
# #     # --------------------------------------------------------
# #
# #     try:
# #         log_price = pipeline.predict(one_df)[0]
# #
# #         # Convert the log-transformed prediction
# #         # back to the original price scale.
# #         base_price = float(np.expm1(log_price))
# #
# #         if not np.isfinite(base_price) or base_price < 0:
# #             st.error(
# #                 "The model returned an invalid price. "
# #                 "Please check the input features and model."
# #             )
# #             st.stop()
# #
# #         # Approximate range used in the original application.
# #         # This is NOT a statistically calibrated prediction interval.
# #         low = max(0.0, base_price - 0.22)
# #         high = base_price + 0.22
# #
# #         # ----------------------------------------------------
# #         # Display results using native Streamlit components
# #         # ----------------------------------------------------
# #
# #         st.success("Prediction completed successfully!")
# #
# #         st.subheader("🏡 Estimated Property Price")
# #
# #         col1, col2, col3 = st.columns(3)
# #
# #         with col1:
# #             st.metric(
# #                 label="Minimum Estimated Price",
# #                 value=f"₹ {low:.2f} Cr"
# #             )
# #
# #         with col2:
# #             st.metric(
# #                 label="Predicted Price",
# #                 value=f"₹ {base_price:.2f} Cr"
# #             )
# #
# #         with col3:
# #             st.metric(
# #                 label="Maximum Estimated Price",
# #                 value=f"₹ {high:.2f} Cr"
# #             )
# #
# #         st.caption(
# #             "The midpoint is the model's estimated price. "
# #             "The displayed range uses a fixed ±₹0.22 Cr adjustment "
# #             "and is not a statistically validated uncertainty interval."
# #         )
# #
# #         # Optional: show the exact input passed to the model.
# #         with st.expander("View property details used for prediction"):
# #             st.dataframe(one_df, use_container_width=True)
# #
# #     except Exception as e:
# #         st.error(
# #             "Prediction failed. Please check the input values "
# #             "and the saved model pipeline."
# #         )
# #         st.exception(e)
#
#
# import pickle
# from pathlib import Path
#
# import numpy as np
# import pandas as pd
# import streamlit as st
#
#
# # ============================================================
# # 1. PAGE CONFIGURATION
# # ============================================================
#
# st.set_page_config(
#     page_title="Gurgaon Property Price Predictor",
#     page_icon="🏠",
#     layout="wide",
#     initial_sidebar_state="collapsed",
# )
#
# # Expected location:
# # Real_Estate Project/
# #   apps/
# #     pages/
# #       price_predictor.py
# #     df.pkl
# #   models/
# #     pipeline.pkl
#
# PROJECT_ROOT = Path(__file__).resolve().parents[2]
# DATA_PATH = PROJECT_ROOT / "apps" / "df.pkl"
# MODEL_PATH = PROJECT_ROOT / "models" / "pipeline.pkl"
#
#
# # ============================================================
# # 2. SESSION STATE AND THEME
# # ============================================================
#
# if "predictor_dark_mode" not in st.session_state:
#     st.session_state.predictor_dark_mode = False
#
# theme_col1, theme_col2 = st.columns([5, 1])
#
# with theme_col2:
#     st.toggle(
#         "Dark mode",
#         key="predictor_dark_mode",
#         help="Switch between light and dark themes.",
#     )
#
# is_dark = st.session_state.predictor_dark_mode
#
# if is_dark:
#     BG = "#101A16"
#     PANEL = "#1B2922"
#     TEXT = "#E5EDE8"
#     MUTED = "#A3B5AA"
#     BORDER = "#34473B"
#     PRIMARY = "#65C69F"
#     BUTTON = "#267653"
#     INPUT = "#24342B"
# else:
#     BG = "#F6F8F6"
#     PANEL = "#FFFFFF"
#     TEXT = "#173D32"
#     MUTED = "#829087"
#     BORDER = "#E5EBE6"
#     PRIMARY = "#329477"
#     BUTTON = "#173D32"
#     INPUT = "#FFFFFF"
#
#
# # ============================================================
# # 3. CUSTOM STYLING
# #    HTML is used only inside the CSS style block.
# #    All visible page content uses native Streamlit components.
# # ============================================================
#
# st.markdown(
#     f"""
#     <style>
#     @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');
#
#     html, body, [class*="css"] {{
#         font-family: 'DM Sans', sans-serif;
#     }}
#
#     .stApp,
#     [data-testid="stAppViewContainer"] {{
#         background-color: {BG};
#         color: {TEXT};
#     }}
#
#     [data-testid="stHeader"] {{
#         background-color: {BG};
#     }}
#
#     #MainMenu, footer {{
#         visibility: hidden;
#     }}
#
#     .block-container {{
#         max-width: 1200px;
#         padding-top: 1.5rem;
#         padding-bottom: 3rem;
#     }}
#
#     h1, h2, h3, h4, p, label {{
#         color: {TEXT};
#     }}
#
#     [data-testid="stCaptionContainer"] {{
#         color: {MUTED};
#     }}
#
#     [data-testid="stMetric"] {{
#         background-color: {PANEL};
#         border: 1px solid {BORDER};
#         border-radius: 14px;
#         padding: 18px;
#     }}
#
#     [data-testid="stMetricLabel"] {{
#         color: {MUTED};
#         font-size: 0.84rem;
#     }}
#
#     [data-testid="stMetricValue"] {{
#         color: {TEXT};
#         font-size: 1.6rem;
#         font-weight: 750;
#     }}
#
#     div[data-testid="stVerticalBlockBorderWrapper"] {{
#         background-color: {PANEL};
#         border: 1px solid {BORDER};
#         border-radius: 14px;
#     }}
#
#     div[data-baseweb="select"] > div,
#     div[data-testid="stNumberInput"] input {{
#         background-color: {INPUT};
#         border-color: {BORDER};
#         color: {TEXT};
#         border-radius: 9px;
#     }}
#
#     div[data-baseweb="popover"],
#     div[data-baseweb="menu"],
#     [role="listbox"],
#     [role="option"] {{
#         background-color: {PANEL};
#         color: {TEXT};
#     }}
#
#     div.stButton > button,
#     div[data-testid="stFormSubmitButton"] > button {{
#         background-color: {BUTTON};
#         color: #FFFFFF;
#         border: 1px solid {BUTTON};
#         border-radius: 9px;
#         min-height: 46px;
#         font-weight: 700;
#         transition: 0.2s;
#     }}
#
#     div.stButton > button:hover,
#     div[data-testid="stFormSubmitButton"] > button:hover {{
#         background-color: #348D67;
#         color: #FFFFFF;
#         border-color: #348D67;
#     }}
#
#     [data-testid="stAlert"] {{
#         border-radius: 10px;
#     }}
#
#     [data-testid="stDataFrame"] {{
#         border: 1px solid {BORDER};
#         border-radius: 10px;
#     }}
#
#     hr {{
#         border-color: {BORDER};
#     }}
#
#     .eyebrow {{
#         color: {PRIMARY};
#         font-size: 0.72rem;
#         font-weight: 800;
#         letter-spacing: 1.7px;
#         text-transform: uppercase;
#     }}
#     </style>
#     """,
#     unsafe_allow_html=True,
# )
#
#
# # ============================================================
# # 4. LOAD DATA AND MODEL
# # ============================================================
#
# @st.cache_data(show_spinner="Loading property dataset...")
# def load_dataframe(path_string):
#     with open(path_string, "rb") as file:
#         return pickle.load(file)
#
#
# @st.cache_resource(show_spinner="Loading trained price prediction model...")
# def load_pipeline(path_string):
#     with open(path_string, "rb") as file:
#         return pickle.load(file)
#
#
# try:
#     if not DATA_PATH.exists():
#         raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")
#
#     if not MODEL_PATH.exists():
#         raise FileNotFoundError(f"Model not found: {MODEL_PATH}")
#
#     df = load_dataframe(str(DATA_PATH))
#     pipeline = load_pipeline(str(MODEL_PATH))
#
# except Exception as exc:
#     st.error(f"Unable to load the property data or model: {exc}")
#     st.info(
#         "Check that apps/df.pkl and models/pipeline.pkl exist "
#         "in the project structure shown in the code comments."
#     )
#     st.stop()
#
#
# # ============================================================
# # 5. VALIDATE REQUIRED DATA COLUMNS
# # ============================================================
#
# required_columns = [
#     "sector",
#     "bedRoom",
#     "bathroom",
#     "balcony",
#     "agePossession",
#     "furnishing_type",
#     "luxury_category",
#     "floor_category",
# ]
#
# missing_columns = [col for col in required_columns if col not in df.columns]
#
# if missing_columns:
#     st.error(
#         "The dataset is missing columns required by this page: "
#         + ", ".join(missing_columns)
#     )
#     st.stop()
#
#
# def get_sorted_options(series):
#     """Return non-null, sorted options while tolerating mixed data types."""
#     values = series.dropna().unique().tolist()
#     try:
#         return sorted(values)
#     except TypeError:
#         return sorted(values, key=lambda value: str(value))
#
#
# def display_value(value):
#     """Format numeric category values without unnecessary decimal places."""
#     if isinstance(value, (int, float, np.integer, np.floating)):
#         if float(value).is_integer():
#             return str(int(value))
#     return str(value)
#
#
# # Build option lists from the training dataframe.
# sector_options = get_sorted_options(df["sector"])
# bedroom_options = get_sorted_options(df["bedRoom"])
# bathroom_options = get_sorted_options(df["bathroom"])
# balcony_options = get_sorted_options(df["balcony"])
# age_options = get_sorted_options(df["agePossession"])
# furnishing_options = get_sorted_options(df["furnishing_type"])
# luxury_options = get_sorted_options(df["luxury_category"])
# floor_options = get_sorted_options(df["floor_category"])
#
# option_groups = {
#     "sector": sector_options,
#     "bedRoom": bedroom_options,
#     "bathroom": bathroom_options,
#     "balcony": balcony_options,
#     "agePossession": age_options,
#     "furnishing_type": furnishing_options,
#     "luxury_category": luxury_options,
#     "floor_category": floor_options,
# }
#
# empty_groups = [name for name, values in option_groups.items() if not values]
#
# if empty_groups:
#     st.error(
#         "No usable options were found for these columns: "
#         + ", ".join(empty_groups)
#     )
#     st.stop()
#
#
# # ============================================================
# # 6. PAGE INTRODUCTION
# # ============================================================
#
# st.markdown(
#     '<p class="eyebrow">PROPERTY VALUATION</p>',
#     unsafe_allow_html=True,
# )
#
# st.title("Gurgaon Property Price Predictor")
#
# st.caption(
#     "Estimate a property's market price using its location, size, "
#     "configuration, furnishing and other characteristics."
# )
#
# st.divider()
#
#
# # ============================================================
# # 7. PROPERTY INPUT FORM
# # ============================================================
#
# st.markdown(
#     '<p class="eyebrow">01 / PROPERTY DETAILS</p>',
#     unsafe_allow_html=True,
# )
#
# st.subheader("Tell us about the property")
# st.caption(
#     "Enter the property's basic details first, then add its area and features."
# )
#
# with st.form("property_prediction_form"):
#
#     # --------------------------------------------------------
#     # Basic property details
#     # --------------------------------------------------------
#
#     st.markdown("#### 🏢 Basic information")
#
#     col1, col2, col3 = st.columns(3)
#
#     with col1:
#         property_type = st.selectbox(
#             "Property type",
#             options=["flat", "house"],
#             format_func=lambda value: value.title(),
#         )
#
#     with col2:
#         sector = st.selectbox(
#             "Sector",
#             options=sector_options,
#         )
#
#     with col3:
#         bedrooms = st.selectbox(
#             "Number of bedrooms",
#             options=bedroom_options,
#             format_func=lambda value: display_value(value),
#         )
#
#     col1, col2, col3 = st.columns(3)
#
#     with col1:
#         bathroom = st.selectbox(
#             "Number of bathrooms",
#             options=bathroom_options,
#             format_func=lambda value: display_value(value),
#         )
#
#     with col2:
#         balcony = st.selectbox(
#             "Balconies",
#             options=balcony_options,
#             format_func=lambda value: display_value(value),
#         )
#
#     with col3:
#         property_age = st.selectbox(
#             "Property age / possession",
#             options=age_options,
#         )
#
#     st.divider()
#
#     # --------------------------------------------------------
#     # Area and amenities
#     # --------------------------------------------------------
#
#     st.markdown("#### 📐 Area and amenities")
#
#     col1, col2, col3 = st.columns(3)
#
#     with col1:
#         built_up_area = st.number_input(
#             "Built-up area (sqft)",
#             min_value=100.0,
#             max_value=50000.0,
#             value=1000.0,
#             step=50.0,
#             help="Enter the built-up area in square feet.",
#         )
#
#     with col2:
#         servant_room = st.selectbox(
#             "Servant room",
#             options=[0.0, 1.0],
#             format_func=lambda value: "Yes" if value == 1.0 else "No",
#         )
#
#     with col3:
#         store_room = st.selectbox(
#             "Store room",
#             options=[0.0, 1.0],
#             format_func=lambda value: "Yes" if value == 1.0 else "No",
#         )
#
#     st.divider()
#
#     # --------------------------------------------------------
#     # Additional features
#     # --------------------------------------------------------
#
#     st.markdown("#### ✨ Additional features")
#
#     col1, col2, col3 = st.columns(3)
#
#     with col1:
#         furnishing_type = st.selectbox(
#             "Furnishing type",
#             options=furnishing_options,
#         )
#
#     with col2:
#         luxury_category = st.selectbox(
#             "Luxury category",
#             options=luxury_options,
#         )
#
#     with col3:
#         floor_category = st.selectbox(
#             "Floor category",
#             options=floor_options,
#         )
#
#     st.divider()
#
#     predict_button = st.form_submit_button(
#         "🔮 Predict property price",
#         type="primary",
#         use_container_width=True,
#     )
#
#
# # ============================================================
# # 8. PREPARE INPUT AND PREDICT
# # ============================================================
#
# if predict_button:
#
#     if built_up_area <= 0:
#         st.error("Please enter a valid built-up area.")
#         st.stop()
#
#     # Keep feature names and order aligned with the training pipeline.
#     input_data = {
#         "property_type": [property_type],
#         "sector": [sector],
#         "bedRoom": [float(bedrooms)],
#         "bathroom": [float(bathroom)],
#         "balcony": [balcony],
#         "agePossession": [property_age],
#         "built_up_area": [float(built_up_area)],
#         "servant room": [float(servant_room)],
#         "store room": [float(store_room)],
#         "furnishing_type": [furnishing_type],
#         "luxury_category": [luxury_category],
#         "floor_category": [floor_category],
#     }
#
#     input_df = pd.DataFrame(input_data)
#
#     try:
#         with st.spinner("Analysing property characteristics..."):
#
#             # Model output is assumed to be log1p(price in Crores).
#             log_price = float(pipeline.predict(input_df)[0])
#
#             if not np.isfinite(log_price):
#                 st.error("The model returned a non-finite prediction.")
#                 st.stop()
#
#             # Reverse log1p transformation.
#             predicted_price = float(np.expm1(log_price))
#
#             if not np.isfinite(predicted_price) or predicted_price < 0:
#                 st.error(
#                     "The model returned an invalid price. "
#                     "Please check the model and input features."
#                 )
#                 st.stop()
#
#         # The fixed range is retained from the original implementation.
#         # It is an illustrative adjustment, not a calibrated confidence interval.
#         margin = 0.22
#         low_price = max(0.0, predicted_price - margin)
#         high_price = predicted_price + margin
#
#         st.session_state["price_prediction_result"] = {
#             "predicted_price": predicted_price,
#             "low_price": low_price,
#             "high_price": high_price,
#             "input_df": input_df.copy(),
#         }
#
#     except Exception as exc:
#         st.error(
#             "Prediction failed. Check that the input columns, data types "
#             "and scikit-learn version match those used when training the model."
#         )
#         st.exception(exc)
#
#
# # ============================================================
# # 9. DISPLAY PREDICTION RESULT
# # ============================================================
#
# result = st.session_state.get("price_prediction_result")
#
# if result is not None:
#
#     st.divider()
#
#     st.markdown(
#         '<p class="eyebrow">02 / YOUR ESTIMATED VALUE</p>',
#         unsafe_allow_html=True,
#     )
#
#     st.subheader("Estimated property price")
#     st.caption(
#         "Your estimate is based on the property characteristics submitted above."
#     )
#
#     with st.container(border=True):
#
#         st.markdown("#### 🏡 Model prediction")
#
#         col1, col2, col3 = st.columns(3)
#
#         col1.metric(
#             "Minimum estimate",
#             f"₹ {result['low_price']:.2f} Cr",
#         )
#
#         col2.metric(
#             "Predicted price",
#             f"₹ {result['predicted_price']:.2f} Cr",
#         )
#
#         col3.metric(
#             "Maximum estimate",
#             f"₹ {result['high_price']:.2f} Cr",
#         )
#
#         st.progress(
#             1.0,
#             text="Prediction generated successfully",
#         )
#
#     st.info(
#         "The midpoint is the model's estimated price. The displayed range "
#         "uses a fixed ±₹0.22 Cr adjustment retained from your original code. "
#         "It is not a statistically validated prediction interval."
#     )
#
#     with st.expander("View property details used for prediction"):
#
#         st.dataframe(
#             result["input_df"],
#             use_container_width=True,
#             hide_index=True,
#         )
#
#     if st.button("Clear prediction", use_container_width=True):
#         del st.session_state["price_prediction_result"]
#         st.rerun()
#
#
# # ============================================================
# # 10. FOOTER
# # ============================================================
#
# st.divider()
# st.caption("Property Price Prediction · Gurgaon Real Estate Project")

# -------------

import pickle
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st


# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Gurgaon Property Price Predictor",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Expected location:
# Real_Estate Project/
#   apps/
#     pages/
#       price_predictor.py
#     df.pkl
#   models/
#     pipeline.pkl

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = PROJECT_ROOT / "apps" / "df.pkl"
MODEL_PATH = PROJECT_ROOT / "models" / "pipeline.pkl"


# ============================================================
# 2. SESSION STATE AND THEME
# ============================================================

# Read the shared theme selected from the main application sidebar.
is_dark = st.session_state.get("site_dark_mode", True)

if is_dark:
    BG = "#101A16"
    PANEL = "#1B2922"
    TEXT = "#E5EDE8"
    MUTED = "#A3B5AA"
    BORDER = "#34473B"
    PRIMARY = "#65C69F"
    BUTTON = "#267653"
    INPUT = "#24342B"
else:
    BG = "#F6F8F6"
    PANEL = "#FFFFFF"
    TEXT = "#173D32"
    MUTED = "#829087"
    BORDER = "#E5EBE6"
    PRIMARY = "#329477"
    BUTTON = "#173D32"
    INPUT = "#FFFFFF"


# ============================================================
# 3. CUSTOM STYLING
#    HTML is used only inside the CSS style block.
#    All visible page content uses native Streamlit components.
# ============================================================

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {{
        font-family: 'DM Sans', sans-serif;
    }}

    html, body, .stApp,
    [data-testid="stApp"],
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"],
    [data-testid="stMainBlockContainer"] {{
        background: {BG} !important;
        color: {TEXT} !important;
    }}

    /* Keep Streamlit's main content and nested layout blocks on the theme. */
    [data-testid="stMain"] [data-testid="stVerticalBlock"],
    [data-testid="stMain"] [data-testid="stHorizontalBlock"],
    [data-testid="stMain"] [data-testid="stForm"] {{
        color: {TEXT} !important;
    }}

    [data-testid="stSidebar"] {{
        background-color: {PANEL} !important;
        border-right: 1px solid {BORDER};
    }}

    [data-testid="stSidebar"] * {{
        color: {TEXT} !important;
    }}

    [data-testid="stHeader"] {{
        background-color: {BG};
    }}

    #MainMenu, footer {{
        visibility: hidden;
    }}

    .block-container {{
        max-width: 1200px;
        padding-top: 1.5rem;
        padding-bottom: 3rem;
    }}

    h1, h2, h3, h4, h5, p, label,
    [data-testid="stMarkdownContainer"],
    [data-testid="stMarkdownContainer"] * {{
        color: {TEXT} !important;
    }}

    [data-testid="stCaptionContainer"],
    [data-testid="stCaptionContainer"] * {{
        color: {MUTED} !important;
    }}

    [data-testid="stCaptionContainer"] {{
        color: {MUTED};
    }}

    [data-testid="stMetric"] {{
        background-color: {PANEL};
        border: 1px solid {BORDER};
        border-radius: 14px;
        padding: 18px;
    }}

    [data-testid="stMetricLabel"] {{
        color: {MUTED};
        font-size: 0.84rem;
    }}

    [data-testid="stMetricValue"] {{
        color: {TEXT};
        font-size: 1.6rem;
        font-weight: 750;
    }}

    div[data-testid="stVerticalBlockBorderWrapper"] {{
        background-color: {PANEL};
        border: 1px solid {BORDER};
        border-radius: 14px;
    }}

    div[data-baseweb="select"] > div,
    div[data-testid="stNumberInput"] input,
    div[data-testid="stTextInput"] input,
    div[data-testid="stTextArea"] textarea {{
        background-color: {INPUT} !important;
        border-color: {BORDER} !important;
        color: {TEXT} !important;
        border-radius: 9px;
    }}

    div[data-baseweb="select"] > div:focus-within,
    div[data-testid="stNumberInput"] input:focus,
    div[data-testid="stTextInput"] input:focus,
    div[data-testid="stTextArea"] textarea:focus {{
        border-color: {PRIMARY} !important;
        box-shadow: 0 0 0 1px {PRIMARY} !important;
    }}

    div[data-baseweb="popover"],
    div[data-baseweb="menu"],
    [role="listbox"],
    [role="option"] {{
        background-color: {PANEL};
        color: {TEXT};
    }}

    div.stButton > button,
    div[data-testid="stFormSubmitButton"] > button {{
        background-color: {BUTTON};
        color: #FFFFFF;
        border: 1px solid {BUTTON};
        border-radius: 9px;
        min-height: 46px;
        font-weight: 700;
        transition: 0.2s;
    }}

    div.stButton > button:hover,
    div[data-testid="stFormSubmitButton"] > button:hover {{
        background-color: #348D67;
        color: #FFFFFF;
        border-color: #348D67;
    }}

    [data-testid="stAlert"] {{
        border-radius: 10px;
    }}

    [data-testid="stDataFrame"] {{
        border: 1px solid {BORDER};
        border-radius: 10px;
    }}

    hr {{
        border-color: {BORDER};
    }}

    .eyebrow {{
        color: {PRIMARY};
        font-size: 0.72rem;
        font-weight: 800;
        letter-spacing: 1.7px;
        text-transform: uppercase;
    }}

    /* Main page and content surfaces */
    [data-testid="stMain"],
    [data-testid="stMainBlockContainer"],
    [data-testid="stForm"],
    [data-testid="stVerticalBlock"] {{
        color: {TEXT};
    }}

    /* Streamlit markdown and headings */
    [data-testid="stMarkdownContainer"],
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] li,
    [data-testid="stMarkdownContainer"] strong,
    [data-testid="stMarkdownContainer"] h1,
    [data-testid="stMarkdownContainer"] h2,
    [data-testid="stMarkdownContainer"] h3,
    [data-testid="stMarkdownContainer"] h4 {{
        color: {TEXT} !important;
    }}

    /* Form labels and help text */
    [data-testid="stWidgetLabel"] p,
    [data-testid="stWidgetLabel"] label,
    [data-testid="stHelp"] p {{
        color: {TEXT} !important;
    }}

    /* Text inside select boxes and number inputs */
    div[data-baseweb="select"] *,
    div[data-testid="stNumberInput"] input,
    div[data-testid="stNumberInput"] button {{
        color: {TEXT} !important;
    }}

    input::placeholder {{
        color: {MUTED} !important;
    }}

    /* Dropdown menu and options */
    div[data-baseweb="popover"] > div,
    div[data-baseweb="menu"] ul,
    div[role="listbox"],
    div[role="option"] {{
        background-color: {PANEL} !important;
        color: {TEXT} !important;
    }}

    /* Expander and result containers */
    [data-testid="stExpander"] details,
    [data-testid="stExpander"] summary,
    [data-testid="stExpander"] {{
        background-color: {PANEL} !important;
        color: {TEXT} !important;
        border-color: {BORDER} !important;
    }}

    /* Toggle label */
    [data-testid="stToggle"] label,
    [data-testid="stToggle"] p {{
        color: {TEXT} !important;
    }}

    /* Alert text adapts to selected theme */
    [data-testid="stAlert"] p {{
        color: {TEXT} !important;
    }}

    /* Divider */
    [data-testid="stMarkdownContainer"] hr,
    hr {{
        border-color: {BORDER} !important;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# 4. LOAD DATA AND MODEL
# ============================================================

@st.cache_data(show_spinner="Loading property dataset...")
def load_dataframe(path_string):
    with open(path_string, "rb") as file:
        return pickle.load(file)


@st.cache_resource(show_spinner="Loading trained price prediction model...")
def load_pipeline(path_string):
    with open(path_string, "rb") as file:
        return pickle.load(file)


try:
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

    df = load_dataframe(str(DATA_PATH))
    pipeline = load_pipeline(str(MODEL_PATH))

except Exception as exc:
    st.error(f"Unable to load the property data or model: {exc}")
    st.info(
        "Check that apps/df.pkl and models/pipeline.pkl exist "
        "in the project structure shown in the code comments."
    )
    st.stop()


# ============================================================
# 5. VALIDATE REQUIRED DATA COLUMNS
# ============================================================

required_columns = [
    "sector",
    "bedRoom",
    "bathroom",
    "balcony",
    "agePossession",
    "furnishing_type",
    "luxury_category",
    "floor_category",
]

missing_columns = [col for col in required_columns if col not in df.columns]

if missing_columns:
    st.error(
        "The dataset is missing columns required by this page: "
        + ", ".join(missing_columns)
    )
    st.stop()


def get_sorted_options(series):
    """Return non-null, sorted options while tolerating mixed data types."""
    values = series.dropna().unique().tolist()
    try:
        return sorted(values)
    except TypeError:
        return sorted(values, key=lambda value: str(value))


def display_value(value):
    """Format numeric category values without unnecessary decimal places."""
    if isinstance(value, (int, float, np.integer, np.floating)):
        if float(value).is_integer():
            return str(int(value))
    return str(value)


# Build option lists from the training dataframe.
sector_options = get_sorted_options(df["sector"])
bedroom_options = get_sorted_options(df["bedRoom"])
bathroom_options = get_sorted_options(df["bathroom"])
balcony_options = get_sorted_options(df["balcony"])
age_options = get_sorted_options(df["agePossession"])
furnishing_options = get_sorted_options(df["furnishing_type"])
luxury_options = get_sorted_options(df["luxury_category"])
floor_options = get_sorted_options(df["floor_category"])

option_groups = {
    "sector": sector_options,
    "bedRoom": bedroom_options,
    "bathroom": bathroom_options,
    "balcony": balcony_options,
    "agePossession": age_options,
    "furnishing_type": furnishing_options,
    "luxury_category": luxury_options,
    "floor_category": floor_options,
}

empty_groups = [name for name, values in option_groups.items() if not values]

if empty_groups:
    st.error(
        "No usable options were found for these columns: "
        + ", ".join(empty_groups)
    )
    st.stop()


# ============================================================
# 6. PAGE INTRODUCTION
# ============================================================

st.markdown(
    '<p class="eyebrow">PROPERTY VALUATION</p>',
    unsafe_allow_html=True,
)

st.title("Gurgaon Property Price Predictor")

st.caption(
    "Estimate a property's market price using its location, size, "
    "configuration, furnishing and other characteristics."
)

st.divider()


# ============================================================
# 7. PROPERTY INPUT FORM
# ============================================================

st.markdown(
    '<p class="eyebrow">01 / PROPERTY DETAILS</p>',
    unsafe_allow_html=True,
)

st.subheader("Tell us about the property")
st.caption(
    "Enter the property's basic details first, then add its area and features."
)

with st.form("property_prediction_form"):

    # --------------------------------------------------------
    # Basic property details
    # --------------------------------------------------------

    st.markdown("#### 🏢 Basic information")

    col1, col2, col3 = st.columns(3)

    with col1:
        property_type = st.selectbox(
            "Property type",
            options=["flat", "house"],
            format_func=lambda value: value.title(),
        )

    with col2:
        sector = st.selectbox(
            "Sector",
            options=sector_options,
        )

    with col3:
        bedrooms = st.selectbox(
            "Number of bedrooms",
            options=bedroom_options,
            format_func=lambda value: display_value(value),
        )

    col1, col2, col3 = st.columns(3)

    with col1:
        bathroom = st.selectbox(
            "Number of bathrooms",
            options=bathroom_options,
            format_func=lambda value: display_value(value),
        )

    with col2:
        balcony = st.selectbox(
            "Balconies",
            options=balcony_options,
            format_func=lambda value: display_value(value),
        )

    with col3:
        property_age = st.selectbox(
            "Property age / possession",
            options=age_options,
        )

    st.divider()

    # --------------------------------------------------------
    # Area and amenities
    # --------------------------------------------------------

    st.markdown("#### 📐 Area and amenities")

    col1, col2, col3 = st.columns(3)

    with col1:
        built_up_area = st.text_input(
            "Built-up area (sqft)",
            value="",
            placeholder="Enter built-up area",
            help="Enter the built-up area in square feet.",
        )

    with col2:
        servant_room = st.selectbox(
            "Servant room",
            options=[0.0, 1.0],
            format_func=lambda value: "Yes" if value == 1.0 else "No",
        )

    with col3:
        store_room = st.selectbox(
            "Store room",
            options=[0.0, 1.0],
            format_func=lambda value: "Yes" if value == 1.0 else "No",
        )

    st.divider()

    # --------------------------------------------------------
    # Additional features
    # --------------------------------------------------------

    st.markdown("#### ✨ Additional features")

    col1, col2, col3 = st.columns(3)

    with col1:
        furnishing_type = st.selectbox(
            "Furnishing type",
            options=furnishing_options,
        )

    with col2:
        luxury_category = st.selectbox(
            "Luxury category",
            options=luxury_options,
        )

    with col3:
        floor_category = st.selectbox(
            "Floor category",
            options=floor_options,
        )

    st.divider()

    predict_button = st.form_submit_button(
        "🔮 Predict property price",
        type="primary",
        use_container_width=True,
    )


# ============================================================
# 8. PREPARE INPUT AND PREDICT
# ============================================================

if predict_button:

    try:
        built_up_area = float(built_up_area)
    except (TypeError, ValueError):
        st.error("Please enter the built-up area in square feet.")
        st.stop()

    if not np.isfinite(built_up_area) or not 100 <= built_up_area <= 50000:
        st.error("Please enter a valid built-up area between 100 and 50,000 sqft.")
        st.stop()

    # Keep feature names and order aligned with the training pipeline.
    input_data = {
        "property_type": [property_type],
        "sector": [sector],
        "bedRoom": [float(bedrooms)],
        "bathroom": [float(bathroom)],
        "balcony": [balcony],
        "agePossession": [property_age],
        "built_up_area": [float(built_up_area)],
        "servant room": [float(servant_room)],
        "store room": [float(store_room)],
        "furnishing_type": [furnishing_type],
        "luxury_category": [luxury_category],
        "floor_category": [floor_category],
    }

    input_df = pd.DataFrame(input_data)

    try:
        with st.spinner("Analysing property characteristics..."):

            # Model output is assumed to be log1p(price in Crores).
            log_price = float(pipeline.predict(input_df)[0])

            if not np.isfinite(log_price):
                st.error("The model returned a non-finite prediction.")
                st.stop()

            # Reverse log1p transformation.
            predicted_price = float(np.expm1(log_price))

            if not np.isfinite(predicted_price) or predicted_price < 0:
                st.error(
                    "The model returned an invalid price. "
                    "Please check the model and input features."
                )
                st.stop()

        # The fixed range is retained from the original implementation.
        # It is an illustrative adjustment, not a calibrated confidence interval.
        margin = 0.22
        low_price = max(0.0, predicted_price - margin)
        high_price = predicted_price + margin

        st.session_state["price_prediction_result"] = {
            "predicted_price": predicted_price,
            "low_price": low_price,
            "high_price": high_price,
        }

    except Exception as exc:
        st.error(
            "Prediction failed. Check that the input columns, data types "
            "and scikit-learn version match those used when training the model."
        )
        st.exception(exc)


# ============================================================
# 9. DISPLAY PREDICTION RESULT
# ============================================================

result = st.session_state.get("price_prediction_result")

if result is not None:

    st.divider()

    st.markdown(
        '<p class="eyebrow">02 / YOUR ESTIMATED VALUE</p>',
        unsafe_allow_html=True,
    )

    st.subheader("Estimated property price")
    st.caption(
        "Your estimate is based on the property characteristics submitted above."
    )

    with st.container(border=True):

        st.markdown("#### 🏡 Model prediction")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Minimum estimate",
            f"₹ {result['low_price']:.2f} Cr",
        )

        col2.metric(
            "Predicted price",
            f"₹ {result['predicted_price']:.2f} Cr",
        )

        col3.metric(
            "Maximum estimate",
            f"₹ {result['high_price']:.2f} Cr",
        )

        st.progress(
            1.0,
            text="Prediction generated successfully",
        )

    st.info(
        "The midpoint is the model's estimated price. The displayed range "
        "uses a fixed ±₹0.22 Cr adjustment retained from your original code. "
        "It is not a statistically validated prediction interval."
    )

    if st.button("Clear prediction", use_container_width=True):
        del st.session_state["price_prediction_result"]
        st.rerun()


# ============================================================
# 10. FOOTER
# ============================================================

st.divider()
st.caption("Property Price Prediction · Gurgaon Real Estate Project")
