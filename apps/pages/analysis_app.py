#
# import streamlit as st
# import pandas as pd
# import plotly.express as px
# import pickle
# from wordcloud import WordCloud
# import matplotlib.pyplot as plt
#
# # --------------------------------------------------
# # 1. PAGE CONFIGURATION
# # --------------------------------------------------
# st.set_page_config(
#     page_title="Real Estate Analytics",
#     page_icon="🏙️",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )
#
# # --------------------------------------------------
# # 2. THEME SWITCH
# # --------------------------------------------------
# if "dark_mode" not in st.session_state:
#     st.session_state.dark_mode = False
#
# st.sidebar.title("Real Estate Analytics")
#
# st.sidebar.toggle(
#     "Dark mode",
#     key="dark_mode",
#     help="Switch between light and dark dashboard themes."
# )
#
# is_dark = st.session_state.dark_mode
#
# if is_dark:
#     bg = "#111827"
#     panel = "#1F2937"
#     sidebar_bg = "#182231"
#     text = "#E5E7EB"
#     muted = "#A8B3C2"
#     border = "#374151"
#     accent = "#5EEAD4"
#     plot_template = "plotly_dark"
#     map_style = "carto-darkmatter"
#     wordcloud_bg = "#1F2937"
#     grid_color = "#374151"
#     wordcloud_cmap = "viridis"
# else:
#     bg = "#F5F7FA"
#     panel = "#FFFFFF"
#     sidebar_bg = "#FFFFFF"
#     text = "#202938"
#     muted = "#64748B"
#     border = "#E2E8F0"
#     accent = "#0F766E"
#     plot_template = "plotly_white"
#     map_style = "open-street-map"
#     wordcloud_bg = "#FFFFFF"
#     grid_color = "#E2E8F0"
#     wordcloud_cmap = "GnBu"
#
# # --------------------------------------------------
# # 3. CUSTOM CSS
# # --------------------------------------------------
# st.markdown(
#     f"""
#     <style>
#         .stApp {{
#             background-color: {bg};
#             color: {text};
#         }}
#
#         [data-testid="stHeader"] {{
#             background-color: {bg};
#         }}
#
#         .block-container {{
#             max-width: 1500px;
#             padding-top: 2rem;
#             padding-bottom: 3rem;
#         }}
#
#         /* Sidebar */
#         [data-testid="stSidebar"] {{
#             background-color: {sidebar_bg};
#             border-right: 1px solid {border};
#         }}
#
#         [data-testid="stSidebar"] h1,
#         [data-testid="stSidebar"] h2,
#         [data-testid="stSidebar"] h3,
#         [data-testid="stSidebar"] label,
#         [data-testid="stSidebar"] p,
#         [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {{
#             color: {text};
#         }}
#
#         [data-testid="stSidebar"] [data-testid="stCaptionContainer"] {{
#             color: {muted};
#         }}
#
#         /* Inputs and dropdowns */
#         [data-testid="stSidebar"] [data-baseweb="select"] > div,
#         [data-testid="stSidebar"] [data-baseweb="input"] > div {{
#             background-color: {panel};
#             border-color: {border};
#             color: {text};
#         }}
#
#         [data-testid="stSidebar"] input {{
#             color: {text} !important;
#             caret-color: {accent};
#         }}
#
#         [data-baseweb="popover"] {{
#             background-color: {panel};
#         }}
#
#         [data-baseweb="menu"],
#         [role="listbox"] {{
#             background-color: {panel};
#             border: 1px solid {border};
#         }}
#
#         [role="option"] {{
#             background-color: {panel};
#             color: {text};
#         }}
#
#         [role="option"]:hover {{
#             background-color: {bg};
#         }}
#
#         /* Main headings */
#         h1, h2, h3, h4 {{
#             color: {text};
#             letter-spacing: -0.35px;
#         }}
#
#         .dashboard-header {{
#             padding: 8px 0 22px 0;
#             border-bottom: 1px solid {border};
#             margin-bottom: 24px;
#         }}
#
#         .dashboard-header h1 {{
#             font-size: 31px;
#             font-weight: 700;
#             margin-bottom: 7px;
#         }}
#
#         .dashboard-header p {{
#             font-size: 14px;
#             color: {muted};
#             margin: 0;
#         }}
#
#         .section-title {{
#             font-size: 21px;
#             font-weight: 650;
#             color: {text};
#             margin-top: 12px;
#             margin-bottom: 5px;
#         }}
#
#         .section-subtitle {{
#             font-size: 13px;
#             color: {muted};
#             margin-bottom: 16px;
#         }}
#
#         /* KPI cards */
#         [data-testid="stMetric"] {{
#             background-color: {panel};
#             border: 1px solid {border};
#             padding: 18px 20px;
#             border-radius: 10px;
#         }}
#
#         [data-testid="stMetricLabel"] {{
#             color: {muted};
#             font-size: 13px;
#         }}
#
#         [data-testid="stMetricValue"] {{
#             color: {text};
#             font-size: 25px;
#             font-weight: 650;
#         }}
#
#         /* Chart surfaces */
#         [data-testid="stPlotlyChart"] {{
#             background-color: {panel};
#             border: 1px solid {border};
#             border-radius: 10px;
#             padding: 5px;
#         }}
#
#         /* Tabs */
#         [data-baseweb="tab-list"] {{
#             gap: 8px;
#         }}
#
#         [data-baseweb="tab"] {{
#             color: {muted};
#         }}
#
#         [data-baseweb="tab-highlight"] {{
#             background-color: {accent};
#         }}
#
#         hr {{
#             border-color: {border};
#         }}
#
#         .dashboard-footer {{
#             border-top: 1px solid {border};
#             padding-top: 18px;
#             margin-top: 32px;
#             text-align: center;
#             color: {muted};
#             font-size: 12px;
#         }}
#     </style>
#     """,
#     unsafe_allow_html=True
# )
#
# # --------------------------------------------------
# # 4. LOAD AND CLEAN DATA
# # --------------------------------------------------
# @st.cache_data
# def load_data():
#     df = pd.read_csv("../data/data_viz1.csv")
#
#     with open("../data/feature_text.pkl", "rb") as file:
#         feature_text = pickle.load(file)
#
#     # Assumption: price is stored in CRORES.
#     # This converts numeric strings such as "1.25" to 1.25.
#     # It also handles strings such as "₹1.25 Cr".
#     if "price" in df.columns:
#         price_text = (
#             df["price"]
#             .astype("string")
#             .str.replace(",", "", regex=False)
#             .str.replace("₹", "", regex=False)
#             .str.replace(
#                 r"\s*(Cr|crore|crores)\s*$",
#                 "",
#                 case=False,
#                 regex=True
#             )
#             .str.strip()
#         )
#
#         df["price"] = pd.to_numeric(
#             price_text,
#             errors="coerce"
#         )
#
#     numeric_cols = [
#         "price_per_sqft",
#         "built_up_area",
#         "latitude",
#         "longitude",
#         "bedRoom"
#     ]
#
#     for col in numeric_cols:
#         if col in df.columns:
#             df[col] = pd.to_numeric(
#                 df[col]
#                 .astype("string")
#                 .str.replace(",", "", regex=False),
#                 errors="coerce"
#             )
#
#     for col in ["sector", "property_type"]:
#         if col in df.columns:
#             df[col] = df[col].astype("string").str.strip()
#
#     return df, feature_text
#
#
# try:
#     new_df, feature_text = load_data()
#
# except FileNotFoundError as e:
#     st.error(f"Required file not found: {e.filename}")
#     st.info(
#         "Make sure data/data_viz1.csv and "
#         "data/feature_text.pkl exist relative to your app."
#     )
#     st.stop()
#
# required_cols = ["price", "sector", "property_type"]
#
# missing_cols = [
#     col for col in required_cols
#     if col not in new_df.columns
# ]
#
# if missing_cols:
#     st.error(f"Missing required columns: {missing_cols}")
#     st.stop()
#
# new_df = new_df.dropna(subset=required_cols).copy()
#
# new_df = new_df[
#     (new_df["price"] > 0) &
#     (new_df["sector"].str.lower() != "nan") &
#     (new_df["property_type"].str.lower() != "nan")
# ].copy()
#
# if new_df.empty:
#     st.warning("No valid property records were found.")
#     st.stop()
#
# # --------------------------------------------------
# # 5. SIDEBAR FILTERS
# # --------------------------------------------------
# st.sidebar.divider()
# st.sidebar.subheader("Property filters")
#
# property_types = sorted(
#     new_df["property_type"].dropna().unique().tolist()
# )
#
# selected_types = st.sidebar.multiselect(
#     "Property type",
#     options=property_types,
#     default=property_types
# )
#
# if not selected_types:
#     st.info("Select at least one property type in the sidebar.")
#     st.stop()
#
# type_df = new_df[
#     new_df["property_type"].isin(selected_types)
# ].copy()
#
# # Prices are in CRORES, so slider values are in CRORES too.
# price_min = float(type_df["price"].min())
# price_max = float(type_df["price"].max())
#
# if price_min < price_max:
#     price_range = st.sidebar.slider(
#         "Price range (₹ Crore)",
#         min_value=price_min,
#         max_value=price_max,
#         value=(price_min, price_max),
#         format="%.2f"
#     )
#
#     filtered_df = type_df[
#         type_df["price"].between(
#             price_range[0],
#             price_range[1]
#         )
#     ].copy()
# else:
#     filtered_df = type_df.copy()
#
# if "bedRoom" in filtered_df.columns:
#     bhk_options = sorted(
#         filtered_df["bedRoom"].dropna().unique().tolist()
#     )
#
#     selected_bhk = st.sidebar.multiselect(
#         "BHK configuration",
#         options=bhk_options,
#         default=bhk_options
#     )
#
#     filtered_df = filtered_df[
#         filtered_df["bedRoom"].isin(selected_bhk)
#     ].copy()
#
# st.sidebar.divider()
#
# st.sidebar.caption(
#     f"{len(filtered_df):,} of {len(new_df):,} properties shown"
# )
#
# if filtered_df.empty:
#     st.warning(
#         "No properties match your filters. "
#         "Try changing the price range or BHK selection."
#     )
#     st.stop()
#
# # --------------------------------------------------
# # 6. HEADER
# # --------------------------------------------------
# st.markdown(
#     """
#     <div class="dashboard-header">
#         <h1>Real Estate Market Overview</h1>
#         <p>
#             Gurgaon property insights · Pricing, location and property features
#         </p>
#     </div>
#     """,
#     unsafe_allow_html=True
# )
#
# # --------------------------------------------------
# # 7. KPI CARDS
# # --------------------------------------------------
# st.markdown(
#     '<div class="section-title">Market snapshot</div>',
#     unsafe_allow_html=True
# )
#
# st.markdown(
#     '<div class="section-subtitle">'
#     'Key statistics for the currently selected properties.'
#     '</div>',
#     unsafe_allow_html=True
# )
#
# c1, c2, c3, c4 = st.columns(4)
#
# avg_price = filtered_df["price"].mean()
#
# avg_ppsf = (
#     filtered_df["price_per_sqft"].mean()
#     if "price_per_sqft" in filtered_df.columns
#     else float("nan")
# )
#
# avg_area = (
#     filtered_df["built_up_area"].mean()
#     if "built_up_area" in filtered_df.columns
#     else float("nan")
# )
#
# with c1:
#     st.metric(
#         "Total listings",
#         f"{len(filtered_df):,}"
#     )
#
# with c2:
#     # Price is already in crores. Do not divide again.
#     st.metric(
#         "Average price",
#         f"₹{avg_price:.2f} Cr"
#     )
#
# with c3:
#     st.metric(
#         "Average price / sqft",
#         f"₹{avg_ppsf:,.0f}" if pd.notna(avg_ppsf) else "N/A"
#     )
#
# with c4:
#     st.metric(
#         "Average built-up area",
#         f"{avg_area:,.0f} sqft" if pd.notna(avg_area) else "N/A"
#     )
#
# st.divider()
#
# # --------------------------------------------------
# # 8. SECTOR MAP
# # --------------------------------------------------
# st.markdown(
#     '<div class="section-title">Sector price map</div>',
#     unsafe_allow_html=True
# )
#
# st.markdown(
#     '<div class="section-subtitle">'
#     'Compare average price per square foot across sectors. '
#     'Hover over a marker to see sector details.'
#     '</div>',
#     unsafe_allow_html=True
# )
#
# map_cols = [
#     "latitude",
#     "longitude",
#     "price_per_sqft",
#     "built_up_area"
# ]
#
# if all(col in filtered_df.columns for col in map_cols):
#
#     map_df = filtered_df.dropna(subset=map_cols).copy()
#
#     map_df = map_df[
#         map_df["latitude"].between(-90, 90) &
#         map_df["longitude"].between(-180, 180) &
#         (map_df["price_per_sqft"] > 0) &
#         (map_df["built_up_area"] > 0)
#     ]
#
#     if not map_df.empty:
#
#         sector_map = (
#             map_df.groupby("sector", as_index=False)
#             .agg(
#                 latitude=("latitude", "mean"),
#                 longitude=("longitude", "mean"),
#                 price_per_sqft=("price_per_sqft", "mean"),
#                 built_up_area=("built_up_area", "mean"),
#                 listings=("sector", "size")
#             )
#         )
#
#         fig_map = px.scatter_map(
#             sector_map,
#             lat="latitude",
#             lon="longitude",
#             color="price_per_sqft",
#             size="listings",
#             size_max=30,
#             color_continuous_scale="Teal",
#             map_style=map_style,
#             zoom=10,
#             height=550,
#             hover_name="sector",
#             hover_data={
#                 "price_per_sqft": ":,.0f",
#                 "built_up_area": ":,.0f",
#                 "listings": True,
#                 "latitude": False,
#                 "longitude": False
#             },
#             labels={
#                 "price_per_sqft": "Average ₹ / sqft",
#                 "built_up_area": "Average area (sqft)",
#                 "listings": "Listings"
#             }
#         )
#
#         fig_map.update_layout(
#             margin=dict(l=0, r=0, t=10, b=0),
#             coloraxis_colorbar=dict(title="₹ / sqft"),
#             paper_bgcolor=panel,
#             font_color=text
#         )
#
#         st.plotly_chart(
#             fig_map,
#             use_container_width=True,
#             key="sector_map"
#         )
#
#         st.caption(
#             "Markers show average listing coordinates in each sector. "
#             "Marker size represents the number of matching listings. "
#             "These are not official sector boundaries."
#         )
#
#     else:
#         st.info("No valid geographic data is available.")
#
# else:
#     st.info("The dataset is missing one or more map columns.")
#
# st.divider()
#
# # --------------------------------------------------
# # 9. PROPERTY ANALYSIS TABS
# # --------------------------------------------------
# st.markdown(
#     '<div class="section-title">Property analysis</div>',
#     unsafe_allow_html=True
# )
#
# tab1, tab2, tab3 = st.tabs([
#     "Area vs. price",
#     "BHK distribution",
#     "Price by BHK"
# ])
#
# # ----- AREA VS PRICE -----
# with tab1:
#
#     st.caption(
#         "Explore the relationship between built-up area and property price."
#     )
#
#     area_cols = ["built_up_area", "price", "bedRoom"]
#
#     if all(col in filtered_df.columns for col in area_cols):
#
#         area_df = filtered_df.dropna(
#             subset=area_cols
#         ).copy()
#
#         area_df = area_df[
#             (area_df["built_up_area"] > 0) &
#             (area_df["price"] > 0)
#         ]
#
#         if not area_df.empty:
#
#             fig_area = px.scatter(
#                 area_df,
#                 x="built_up_area",
#                 y="price",
#                 color="bedRoom",
#                 hover_data=["sector", "property_type"],
#                 opacity=0.75,
#                 template=plot_template,
#                 color_continuous_scale="Teal",
#                 labels={
#                     "built_up_area": "Built-up area (sqft)",
#                     "price": "Property price (₹ Crore)",
#                     "bedRoom": "BHK"
#                 }
#             )
#
#             fig_area.update_layout(
#                 height=470,
#                 margin=dict(l=10, r=10, t=25, b=10),
#                 paper_bgcolor=panel,
#                 plot_bgcolor=panel,
#                 font_color=text
#             )
#
#             fig_area.update_xaxes(gridcolor=grid_color)
#             fig_area.update_yaxes(gridcolor=grid_color)
#
#             st.plotly_chart(
#                 fig_area,
#                 use_container_width=True
#             )
#
#         else:
#             st.info("No valid area and price data is available.")
#
#     else:
#         st.info("Required area analysis columns are missing.")
#
# # ----- BHK DISTRIBUTION -----
# with tab2:
#
#     st.caption(
#         "Compare listing counts across BHK configurations."
#     )
#
#     sectors = sorted(
#         filtered_df["sector"].dropna().astype(str).unique().tolist()
#     )
#
#     selected_sector = st.selectbox(
#         "Sector",
#         ["All sectors"] + sectors,
#         key="distribution_sector"
#     )
#
#     if selected_sector == "All sectors":
#         pie_df = filtered_df.copy()
#     else:
#         pie_df = filtered_df[
#             filtered_df["sector"].astype(str) == selected_sector
#         ].copy()
#
#     if "bedRoom" in pie_df.columns:
#
#         pie_df = pie_df.dropna(subset=["bedRoom"])
#
#         if not pie_df.empty:
#
#             counts = (
#                 pie_df["bedRoom"]
#                 .value_counts()
#                 .sort_index()
#                 .rename_axis("BHK")
#                 .reset_index(name="Listings")
#             )
#
#             fig_pie = px.pie(
#                 counts,
#                 names="BHK",
#                 values="Listings",
#                 hole=0.45,
#                 template=plot_template,
#                 color_discrete_sequence=px.colors.qualitative.Set2
#             )
#
#             fig_pie.update_traces(
#                 textposition="inside",
#                 textinfo="percent+label",
#                 hovertemplate=(
#                     "%{label} BHK"
#                     "<br>Listings: %{value}"
#                     "<br>Share: %{percent}<extra></extra>"
#                 )
#             )
#
#             fig_pie.update_layout(
#                 height=470,
#                 margin=dict(l=10, r=10, t=25, b=10),
#                 paper_bgcolor=panel,
#                 font_color=text
#             )
#
#             st.plotly_chart(
#                 fig_pie,
#                 use_container_width=True
#             )
#
#         else:
#             st.info("No BHK data is available.")
#
# # ----- PRICE BY BHK -----
# with tab3:
#
#     st.caption(
#         "Compare price ranges and outliers across BHK categories."
#     )
#
#     if "bedRoom" in filtered_df.columns:
#
#         box_df = filtered_df.dropna(
#             subset=["bedRoom", "price"]
#         ).copy()
#
#         box_df = box_df[box_df["bedRoom"] <= 4]
#
#         if not box_df.empty:
#
#             fig_box = px.box(
#                 box_df,
#                 x="bedRoom",
#                 y="price",
#                 color="bedRoom",
#                 points="outliers",
#                 template=plot_template,
#                 color_discrete_sequence=px.colors.qualitative.Set2,
#                 labels={
#                     "bedRoom": "BHK configuration",
#                     "price": "Property price (₹ Crore)"
#                 }
#             )
#
#             fig_box.update_layout(
#                 height=470,
#                 showlegend=False,
#                 margin=dict(l=10, r=10, t=25, b=10),
#                 paper_bgcolor=panel,
#                 plot_bgcolor=panel,
#                 font_color=text
#             )
#
#             fig_box.update_xaxes(gridcolor=grid_color)
#             fig_box.update_yaxes(gridcolor=grid_color)
#
#             st.plotly_chart(
#                 fig_box,
#                 use_container_width=True
#             )
#
#         else:
#             st.info("No matching properties are available.")
#
# st.divider()
#
# # --------------------------------------------------
# # 10. PRICE DISTRIBUTION
# # --------------------------------------------------
# st.markdown(
#     '<div class="section-title">Price distribution</div>',
#     unsafe_allow_html=True
# )
#
# st.markdown(
#     '<div class="section-subtitle">'
#     'Compare property prices across the selected property types.'
#     '</div>',
#     unsafe_allow_html=True
# )
#
# dist_df = filtered_df.dropna(
#     subset=["price", "property_type"]
# ).copy()
#
# if not dist_df.empty:
#
#     fig_dist = px.histogram(
#         dist_df,
#         x="price",
#         color="property_type",
#         marginal="box",
#         barmode="overlay",
#         histnorm="probability density",
#         opacity=0.65,
#         nbins=40,
#         template=plot_template,
#         color_discrete_sequence=["#0F766E", "#E9A23B"],
#         labels={
#             "price": "Property price (₹ Crore)",
#             "property_type": "Property type",
#             "density": "Probability density"
#         }
#     )
#
#     fig_dist.update_layout(
#         height=470,
#         paper_bgcolor=panel,
#         plot_bgcolor=panel,
#         font_color=text,
#         margin=dict(l=10, r=10, t=25, b=10),
#         legend_title_text="Property type"
#     )
#
#     fig_dist.update_xaxes(gridcolor=grid_color)
#     fig_dist.update_yaxes(gridcolor=grid_color)
#
#     st.plotly_chart(
#         fig_dist,
#         use_container_width=True
#     )
#
# else:
#     st.info("No price data is available.")
#
# st.divider()
#
# # --------------------------------------------------
# # 11. FEATURE WORD CLOUD
# # --------------------------------------------------
# st.markdown(
#     '<div class="section-title">Property features</div>',
#     unsafe_allow_html=True
# )
#
# st.markdown(
#     '<div class="section-subtitle">'
#     'Frequently occurring terms from the extracted property features.'
#     '</div>',
#     unsafe_allow_html=True
# )
#
# wordcloud_text = (
#     feature_text
#     if isinstance(feature_text, str)
#     else str(feature_text)
# )
#
# if wordcloud_text.strip():
#
#     wc = WordCloud(
#         width=1100,
#         height=450,
#         background_color=wordcloud_bg,
#         stopwords={"s"},
#         max_words=120,
#         min_font_size=10,
#         colormap=wordcloud_cmap,
#         collocations=False
#     ).generate(wordcloud_text)
#
#     fig_wc, ax = plt.subplots(figsize=(12, 5))
#
#     fig_wc.patch.set_facecolor(panel)
#     ax.set_facecolor(panel)
#
#     ax.imshow(wc, interpolation="bilinear")
#     ax.axis("off")
#
#     fig_wc.tight_layout(pad=0)
#
#     st.pyplot(
#         fig_wc,
#         use_container_width=True
#     )
#
#     plt.close(fig_wc)
#
# else:
#     st.info("No feature text is available.")
#
# # --------------------------------------------------
# # 12. FOOTER
# # --------------------------------------------------
# st.markdown(
#     """
#     <div class="dashboard-footer">
#         Real Estate Analytics · Gurgaon
#     </div>
#     """,
#     unsafe_allow_html=True
# )


# ----------------------------
import pickle
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st
from wordcloud import WordCloud


# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Real Estate Analytics",
    page_icon="🏙️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# analysis_app.py is expected at apps/pages/analysis_app.py.
# Shared analytics data is expected at apps/data/.
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


# ============================================================
# 2. SESSION STATE AND THEME
# ============================================================

# Read the shared theme selected from the main application sidebar.
is_dark = st.session_state.get("site_dark_mode", True)

st.sidebar.title("Market Analytics")
st.sidebar.caption("Gurgaon · Real estate intelligence")

if is_dark:
    BG = "#101A16"
    PANEL = "#1B2922"
    SIDEBAR_BG = "#14221B"
    TEXT = "#E5EDE8"
    MUTED = "#A3B5AA"
    BORDER = "#34473B"
    PRIMARY = "#65C69F"
    PLOT_TEMPLATE = "plotly_dark"
    MAP_STYLE = "carto-darkmatter"
    WORDCLOUD_BG = "#1B2922"
    GRID_COLOR = "#34473B"
    WORDCLOUD_CMAP = "viridis"
else:
    BG = "#F6F8F6"
    PANEL = "#FFFFFF"
    SIDEBAR_BG = "#FFFFFF"
    TEXT = "#173D32"
    MUTED = "#829087"
    BORDER = "#E5EBE6"
    PRIMARY = "#329477"
    PLOT_TEMPLATE = "plotly_white"
    MAP_STYLE = "open-street-map"
    WORDCLOUD_BG = "#FFFFFF"
    GRID_COLOR = "#E5EBE6"
    WORDCLOUD_CMAP = "GnBu"


# ============================================================
# 3. VISUAL STYLING
#    CSS is used only for styling. Dashboard content is rendered
#    with native Streamlit components to avoid raw HTML display.
# ============================================================

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {{
        font-family: 'DM Sans', sans-serif;
    }}

    .stApp,
    [data-testid="stAppViewContainer"] {{
        background-color: {BG};
        color: {TEXT};
    }}

    [data-testid="stHeader"] {{
        background-color: {BG};
    }}

    #MainMenu, footer {{
        visibility: hidden;
    }}

    .block-container {{
        max-width: 1450px;
        padding-top: 1.7rem;
        padding-bottom: 3rem;
    }}

    [data-testid="stSidebar"] {{
        background-color: {SIDEBAR_BG};
        border-right: 1px solid {BORDER};
    }}

    [data-testid="stSidebar"] * {{
        color: {TEXT};
    }}

    h1, h2, h3, h4, p, label {{
        color: {TEXT};
    }}

    [data-testid="stCaptionContainer"] {{
        color: {MUTED};
    }}

    [data-testid="stMetric"] {{
        background-color: {PANEL};
        border: 1px solid {BORDER};
        border-radius: 14px;
        padding: 17px 19px;
    }}

    [data-testid="stMetricLabel"] {{
        color: {MUTED};
        font-size: 0.83rem;
    }}

    [data-testid="stMetricValue"] {{
        color: {TEXT};
        font-size: 1.55rem;
        font-weight: 750;
    }}

    div[data-testid="stVerticalBlockBorderWrapper"] {{
        background-color: {PANEL};
        border: 1px solid {BORDER};
        border-radius: 14px;
    }}

    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div,
    div[data-testid="stNumberInput"] input {{
        background-color: {PANEL};
        border-color: {BORDER};
        color: {TEXT};
        border-radius: 9px;
    }}

    div[data-baseweb="popover"],
    div[data-baseweb="menu"],
    [role="listbox"],
    [role="option"] {{
        background-color: {PANEL};
        color: {TEXT};
    }}

    [data-baseweb="tab-list"] {{
        gap: 8px;
    }}

    [data-baseweb="tab"] {{
        color: {MUTED};
        font-weight: 600;
    }}

    [aria-selected="true"][data-baseweb="tab"] {{
        color: {PRIMARY};
    }}

    div.stButton > button,
    div[data-testid="stDownloadButton"] > button {{
        background-color: #267653;
        color: #FFFFFF;
        border: 1px solid #267653;
        border-radius: 9px;
        min-height: 42px;
        font-weight: 700;
    }}

    div.stButton > button:hover,
    div[data-testid="stDownloadButton"] > button:hover {{
        background-color: #348D67;
        color: #FFFFFF;
        border-color: #348D67;
    }}

    [data-testid="stPlotlyChart"] {{
        background-color: {PANEL};
        border: 1px solid {BORDER};
        border-radius: 14px;
        padding: 5px;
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
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# 4. DATA LOADING AND CLEANING
# ============================================================

@st.cache_data(show_spinner="Loading real estate data...")
def load_data():
    csv_path = DATA_DIR / "data_viz1.csv"
    feature_path = DATA_DIR / "feature_text.pkl"

    if not csv_path.exists():
        raise FileNotFoundError(f"Dataset not found: {csv_path}")
    if not feature_path.exists():
        raise FileNotFoundError(f"Feature text file not found: {feature_path}")

    df = pd.read_csv(csv_path)

    with feature_path.open("rb") as file:
        feature_text = pickle.load(file)

    # Prices are expected to be stored in ₹ Crores.
    if "price" in df.columns:
        price_text = (
            df["price"]
            .astype("string")
            .str.replace(",", "", regex=False)
            .str.replace("₹", "", regex=False)
            .str.replace(
                r"\s*(Cr|crore|crores)\s*$",
                "",
                case=False,
                regex=True,
            )
            .str.strip()
        )
        df["price"] = pd.to_numeric(price_text, errors="coerce")

    numeric_cols = [
        "price_per_sqft",
        "built_up_area",
        "latitude",
        "longitude",
        "bedRoom",
    ]

    for col in numeric_cols:
        if col in df.columns:
            cleaned = (
                df[col]
                .astype("string")
                .str.replace(",", "", regex=False)
                .str.strip()
            )
            df[col] = pd.to_numeric(cleaned, errors="coerce")

    for col in ["sector", "property_type"]:
        if col in df.columns:
            df[col] = df[col].astype("string").str.strip()

    return df, feature_text


try:
    raw_df, feature_text = load_data()
except Exception as exc:
    st.error(f"Unable to load dashboard data: {exc}")
    st.info(
        "Expected files: apps/data/data_viz1.csv and "
        "apps/data/feature_text.pkl. Check the paths and filenames."
    )
    st.stop()

required_cols = ["price", "sector", "property_type"]
missing_cols = [col for col in required_cols if col not in raw_df.columns]

if missing_cols:
    st.error(f"Required columns are missing from the dataset: {missing_cols}")
    st.stop()

df = raw_df.dropna(subset=required_cols).copy()
df = df[
    (df["price"] > 0)
    & (df["sector"].astype(str).str.lower() != "nan")
    & (df["property_type"].astype(str).str.lower() != "nan")
].copy()

if df.empty:
    st.warning("No valid property records were found in the dataset.")
    st.stop()


# ============================================================
# 5. SIDEBAR FILTERS
# ============================================================

st.sidebar.divider()
st.sidebar.subheader("Explore the market")
st.sidebar.caption("Filters update the KPIs, map and charts.")

property_types = sorted(df["property_type"].dropna().astype(str).unique())
selected_types = st.sidebar.multiselect(
    "Property type",
    options=property_types,
    default=property_types,
)

if not selected_types:
    st.info("Select at least one property type from the sidebar.")
    st.stop()

filtered = df[df["property_type"].astype(str).isin(selected_types)].copy()

sector_options = sorted(filtered["sector"].dropna().astype(str).unique())
selected_sectors = st.sidebar.multiselect(
    "Sector",
    options=sector_options,
    default=sector_options,
)

if not selected_sectors:
    st.info("Select at least one sector from the sidebar.")
    st.stop()

filtered = filtered[filtered["sector"].astype(str).isin(selected_sectors)].copy()

if filtered.empty:
    st.warning("No properties match the selected property type and sector filters.")
    st.stop()

# Prices are in Crores.
price_min = float(filtered["price"].min())
price_max = float(filtered["price"].max())

st.sidebar.markdown("**Price range (₹ Crore)**")
if price_min < price_max:
    price_range = st.sidebar.slider(
        "Select minimum and maximum price",
        min_value=price_min,
        max_value=price_max,
        value=(price_min, price_max),
        format="%.2f",
        label_visibility="collapsed",
    )
    filtered = filtered[
        filtered["price"].between(price_range[0], price_range[1])
    ].copy()
else:
    st.sidebar.caption(f"Available price: ₹{price_min:.2f} Cr")

if "bedRoom" in filtered.columns:
    bhk_options = sorted(filtered["bedRoom"].dropna().unique().tolist())
    if bhk_options:
        selected_bhk = st.sidebar.multiselect(
            "BHK configuration",
            options=bhk_options,
            default=bhk_options,
            format_func=lambda value: f"{value:g} BHK",
        )
        if not selected_bhk:
            st.info("Select at least one BHK configuration from the sidebar.")
            st.stop()
        filtered = filtered[filtered["bedRoom"].isin(selected_bhk)].copy()

if "built_up_area" in filtered.columns:
    valid_areas = filtered["built_up_area"].dropna()
    if not valid_areas.empty and valid_areas.min() < valid_areas.max():
        area_min = float(valid_areas.min())
        area_max = float(valid_areas.max())
        st.sidebar.markdown("**Built-up area (sqft)**")
        area_range = st.sidebar.slider(
            "Select built-up area range",
            min_value=area_min,
            max_value=area_max,
            value=(area_min, area_max),
            format="%.0f",
            label_visibility="collapsed",
        )
        filtered = filtered[
            filtered["built_up_area"].between(area_range[0], area_range[1])
        ].copy()

st.sidebar.divider()
st.sidebar.metric("Matching listings", f"{len(filtered):,}")
st.sidebar.caption(f"Showing {len(filtered):,} of {len(df):,} valid records.")

if filtered.empty:
    st.warning("No properties match all selected filters. Adjust the sidebar filters.")
    st.stop()


# ============================================================
# 6. PAGE HEADER
# ============================================================

st.title("Real Estate Market Overview")
st.caption(
    "Gurgaon property insights · Pricing, location and property features"
)
st.divider()


# ============================================================
# 7. MARKET SNAPSHOT
# ============================================================

st.markdown('<p class="eyebrow">MARKET SNAPSHOT</p>', unsafe_allow_html=True)
st.subheader("Your market at a glance")
st.caption("Key statistics for the properties matching your current filters.")

avg_price = filtered["price"].mean()
median_price = filtered["price"].median()
avg_ppsf = (
    filtered["price_per_sqft"].mean()
    if "price_per_sqft" in filtered.columns
    else np.nan
)
avg_area = (
    filtered["built_up_area"].mean()
    if "built_up_area" in filtered.columns
    else np.nan
)

k1, k2, k3, k4 = st.columns(4)
k1.metric("Total listings", f"{len(filtered):,}")
k2.metric("Average price", f"₹{avg_price:.2f} Cr", help="Prices are displayed in Crores.")
k3.metric(
    "Average price / sqft",
    f"₹{avg_ppsf:,.0f}" if pd.notna(avg_ppsf) else "N/A",
)
k4.metric(
    "Average built-up area",
    f"{avg_area:,.0f} sqft" if pd.notna(avg_area) else "N/A",
)

with st.expander("More market statistics"):
    extra1, extra2, extra3 = st.columns(3)
    extra1.metric("Median property price", f"₹{median_price:.2f} Cr")
    extra2.metric("Sectors represented", f"{filtered['sector'].nunique():,}")
    extra3.metric("Property types", f"{filtered['property_type'].nunique():,}")


# ============================================================
# 8. PLOTLY THEME HELPER
# ============================================================

def style_figure(fig, height=450):
    fig.update_layout(
        template=PLOT_TEMPLATE,
        height=height,
        paper_bgcolor=PANEL,
        plot_bgcolor=PANEL,
        font=dict(color=TEXT, family="DM Sans"),
        margin=dict(l=15, r=15, t=45, b=15),
        legend_title_font=dict(color=TEXT),
        hoverlabel=dict(
            bgcolor=PANEL,
            font_color=TEXT,
            bordercolor=BORDER,
        ),
    )
    fig.update_xaxes(gridcolor=GRID_COLOR, zerolinecolor=GRID_COLOR)
    fig.update_yaxes(gridcolor=GRID_COLOR, zerolinecolor=GRID_COLOR)
    return fig


# ============================================================
# 9. GEOGRAPHIC MARKET EXPLORER
# ============================================================

st.divider()
st.markdown('<p class="eyebrow">LOCATION INTELLIGENCE</p>', unsafe_allow_html=True)
st.subheader("Explore Gurgaon by sector")
st.caption(
    "Each marker represents average listing coordinates for a sector. "
    "Marker size represents listing count."
)

map_cols = ["latitude", "longitude", "price_per_sqft", "built_up_area"]

if all(col in filtered.columns for col in map_cols):
    map_df = filtered.dropna(subset=map_cols).copy()
    map_df = map_df[
        map_df["latitude"].between(-90, 90)
        & map_df["longitude"].between(-180, 180)
        & (map_df["price_per_sqft"] > 0)
        & (map_df["built_up_area"] > 0)
    ]

    if not map_df.empty:
        sector_map = (
            map_df.groupby("sector", as_index=False)
            .agg(
                latitude=("latitude", "mean"),
                longitude=("longitude", "mean"),
                price_per_sqft=("price_per_sqft", "mean"),
                built_up_area=("built_up_area", "mean"),
                listings=("sector", "size"),
                average_price=("price", "mean"),
            )
        )

        map_col1, map_col2 = st.columns([3, 1])
        with map_col2:
            map_color_metric = st.selectbox(
                "Colour markers by",
                ["price_per_sqft", "average_price", "listings"],
                format_func=lambda value: {
                    "price_per_sqft": "Average price / sqft",
                    "average_price": "Average property price",
                    "listings": "Number of listings",
                }[value],
            )

        color_labels = {
            "price_per_sqft": "Average ₹ / sqft",
            "average_price": "Average price (₹ Cr)",
            "listings": "Listings",
        }

        fig_map = px.scatter_map(
            sector_map,
            lat="latitude",
            lon="longitude",
            color=map_color_metric,
            size="listings",
            size_max=32,
            color_continuous_scale="Teal",
            map_style=MAP_STYLE,
            zoom=10,
            height=560,
            hover_name="sector",
            hover_data={
                "price_per_sqft": ":,.0f",
                "average_price": ":.2f",
                "built_up_area": ":,.0f",
                "listings": True,
                "latitude": False,
                "longitude": False,
            },
            labels={
                "price_per_sqft": "Average ₹ / sqft",
                "average_price": "Average price (₹ Cr)",
                "built_up_area": "Average area (sqft)",
                "listings": "Listings",
                map_color_metric: color_labels[map_color_metric],
            },
        )
        fig_map = style_figure(fig_map, height=560)
        fig_map.update_layout(
            map_style=MAP_STYLE,
            margin=dict(l=0, r=0, t=10, b=0),
        )
        with map_col1:
            st.plotly_chart(
                fig_map,
                use_container_width=True,
                key="analytics_sector_map",
            )

        st.caption(
            "Map markers are approximate sector-level averages, not official "
            "sector boundary polygons."
        )

        with st.expander("View sector-level statistics"):
            st.dataframe(
                sector_map.sort_values("price_per_sqft", ascending=False).rename(
                    columns={
                        "sector": "Sector",
                        "price_per_sqft": "Avg. price / sqft",
                        "average_price": "Avg. price (Cr)",
                        "built_up_area": "Avg. area (sqft)",
                        "listings": "Listings",
                    }
                ),
                use_container_width=True,
                hide_index=True,
            )
    else:
        st.info("No valid geographic records are available for the current filters.")
else:
    st.info("The dataset does not contain all required map columns.")


# ============================================================
# 10. INTERACTIVE PROPERTY ANALYSIS
# ============================================================

st.divider()
st.markdown('<p class="eyebrow">PROPERTY INSIGHTS</p>', unsafe_allow_html=True)
st.subheader("Understand the properties")
st.caption("Switch between analyses. Each chart responds to your sidebar filters.")

tab_area, tab_bhk, tab_sector, tab_price = st.tabs(
    ["Area vs. price", "BHK distribution", "Sector comparison", "Price by BHK"]
)

with tab_area:
    st.markdown("#### Does a larger property cost more?")
    st.caption("Explore the relationship between built-up area and listing price.")

    required = ["built_up_area", "price"]
    if all(col in filtered.columns for col in required):
        area_df = filtered.dropna(subset=required).copy()
        area_df = area_df[
            (area_df["built_up_area"] > 0) & (area_df["price"] > 0)
        ]

        if not area_df.empty:
            color_by = (
                "bedRoom"
                if "bedRoom" in area_df.columns and area_df["bedRoom"].nunique() > 1
                else "property_type"
            )
            fig_area = px.scatter(
                area_df,
                x="built_up_area",
                y="price",
                color=color_by,
                hover_data=[
                    col for col in ["sector", "property_type", "bedRoom", "price_per_sqft"]
                    if col in area_df.columns
                ],
                opacity=0.75,
                color_continuous_scale="Teal",
                labels={
                    "built_up_area": "Built-up area (sqft)",
                    "price": "Property price (₹ Crore)",
                    "bedRoom": "BHK",
                    "property_type": "Property type",
                },
            )
            fig_area = style_figure(fig_area, 470)
            st.plotly_chart(fig_area, use_container_width=True)

            if len(area_df) >= 2:
                correlation = area_df["built_up_area"].corr(area_df["price"])
                st.metric(
                    "Area-price correlation",
                    f"{correlation:.2f}" if pd.notna(correlation) else "N/A",
                    help="Pearson correlation: values closer to 1 indicate a stronger positive linear relationship.",
                )
        else:
            st.info("No valid area and price records match the current filters.")
    else:
        st.info("The dataset needs built_up_area and price columns for this chart.")

with tab_bhk:
    st.markdown("#### Which BHK configuration is most common?")
    st.caption("Choose a sector to inspect its BHK listing mix.")

    if "bedRoom" in filtered.columns:
        sector_choices = ["All selected sectors"] + sorted(
            filtered["sector"].dropna().astype(str).unique().tolist()
        )
        chosen_sector = st.selectbox(
            "Focus on a sector",
            sector_choices,
            key="bhk_distribution_sector",
        )

        bhk_df = filtered.copy()
        if chosen_sector != "All selected sectors":
            bhk_df = bhk_df[bhk_df["sector"].astype(str) == chosen_sector]

        bhk_counts = (
            bhk_df["bedRoom"]
            .dropna()
            .value_counts()
            .sort_index()
            .rename_axis("BHK")
            .reset_index(name="Listings")
        )

        if not bhk_counts.empty:
            fig_bhk = px.pie(
                bhk_counts,
                names="BHK",
                values="Listings",
                hole=0.52,
                color_discrete_sequence=px.colors.qualitative.Set2,
            )
            fig_bhk.update_traces(
                textposition="inside",
                textinfo="percent+label",
                hovertemplate="%{label} BHK<br>Listings: %{value}<br>Share: %{percent}<extra></extra>",
            )
            fig_bhk = style_figure(fig_bhk, 470)
            st.plotly_chart(fig_bhk, use_container_width=True)
        else:
            st.info("No BHK records are available for this selection.")
    else:
        st.info("The dataset does not contain a bedRoom column.")

with tab_sector:
    st.markdown("#### Compare average prices across sectors")
    st.caption("Choose the measure used to rank sectors.")

    sector_measure = st.radio(
        "Compare sectors by",
        ["Average property price", "Average price / sqft", "Number of listings"],
        horizontal=True,
        key="sector_comparison_measure",
    )

    measure_map = {
        "Average property price": ("price", "Average price (₹ Crore)"),
        "Average price / sqft": ("price_per_sqft", "Average price / sqft (₹)"),
        "Number of listings": ("price", "Number of listings"),
    }
    measure_col, measure_label = measure_map[sector_measure]

    if measure_col in filtered.columns:
        if sector_measure == "Number of listings":
            sector_stats = filtered.groupby("sector").size().reset_index(name="value")
        else:
            sector_stats = (
                filtered.groupby("sector")[measure_col]
                .mean()
                .reset_index(name="value")
            )

        sector_stats = sector_stats.dropna(subset=["value"])
        sector_stats = sector_stats.sort_values("value", ascending=False).head(20)

        if not sector_stats.empty:
            fig_sector = px.bar(
                sector_stats.sort_values("value"),
                x="value",
                y="sector",
                orientation="h",
                color="value",
                color_continuous_scale="Teal",
                labels={"value": measure_label, "sector": "Sector"},
                text_auto=".2f",
            )
            fig_sector = style_figure(
                fig_sector,
                height=max(420, len(sector_stats) * 27),
            )
            fig_sector.update_layout(coloraxis_showscale=False)
            st.plotly_chart(fig_sector, use_container_width=True)
        else:
            st.info("No sector statistics are available.")
    else:
        st.info(f"The dataset does not contain the {measure_col} column.")

with tab_price:
    st.markdown("#### How do prices vary by BHK?")
    st.caption("The box plot shows the median, spread and potential outliers.")

    if "bedRoom" in filtered.columns:
        box_df = filtered.dropna(subset=["bedRoom", "price"]).copy()
        box_df = box_df[box_df["price"] > 0]

        if not box_df.empty:
            fig_box = px.box(
                box_df,
                x="bedRoom",
                y="price",
                color="bedRoom",
                points="outliers",
                color_discrete_sequence=px.colors.qualitative.Set2,
                labels={
                    "bedRoom": "BHK configuration",
                    "price": "Property price (₹ Crore)",
                },
            )
            fig_box = style_figure(fig_box, 470)
            fig_box.update_layout(showlegend=False)
            st.plotly_chart(fig_box, use_container_width=True)
        else:
            st.info("No price-by-BHK records match the current filters.")
    else:
        st.info("The dataset does not contain a bedRoom column.")


# ============================================================
# 11. PRICE DISTRIBUTION
# ============================================================

st.divider()
st.markdown('<p class="eyebrow">PRICE INTELLIGENCE</p>', unsafe_allow_html=True)
st.subheader("How are property prices distributed?")
st.caption("Inspect the price distribution for the selected property types.")

dist_df = filtered.dropna(subset=["price", "property_type"]).copy()

if not dist_df.empty:
    histogram_mode = st.radio(
        "Distribution view",
        ["Overlay", "Side by side"],
        horizontal=True,
        key="price_distribution_mode",
    )

    fig_dist = px.histogram(
        dist_df,
        x="price",
        color="property_type",
        marginal="box",
        barmode="overlay" if histogram_mode == "Overlay" else "group",
        opacity=0.65,
        nbins=40,
        color_discrete_sequence=["#329477", "#E9A23B", "#6487C5", "#A77BC8"],
        labels={
            "price": "Property price (₹ Crore)",
            "property_type": "Property type",
            "count": "Listings",
        },
    )
    fig_dist = style_figure(fig_dist, 470)
    st.plotly_chart(fig_dist, use_container_width=True)
else:
    st.info("No price records are available for the current selection.")


# ============================================================
# 12. PROPERTY FEATURE WORD CLOUD
# ============================================================

st.divider()
st.markdown('<p class="eyebrow">PROPERTY FEATURES</p>', unsafe_allow_html=True)
st.subheader("What features appear in property descriptions?")
st.caption("A word cloud of frequently occurring terms in the extracted feature text.")

if isinstance(feature_text, str):
    wordcloud_text = feature_text
elif isinstance(feature_text, (list, tuple, set)):
    wordcloud_text = " ".join(map(str, feature_text))
else:
    wordcloud_text = str(feature_text)

if wordcloud_text.strip():
    wc = WordCloud(
        width=1200,
        height=460,
        background_color=WORDCLOUD_BG,
        stopwords={"s"},
        max_words=120,
        min_font_size=10,
        colormap=WORDCLOUD_CMAP,
        collocations=False,
    ).generate(wordcloud_text)

    fig_wc, ax = plt.subplots(figsize=(13, 5))
    fig_wc.patch.set_facecolor(PANEL)
    ax.set_facecolor(PANEL)
    ax.imshow(wc, interpolation="bilinear")
    ax.axis("off")
    fig_wc.tight_layout(pad=0)

    st.pyplot(fig_wc, use_container_width=True)
    plt.close(fig_wc)
else:
    st.info("No feature text is available to generate the word cloud.")


# ============================================================
# 13. FILTERED DATA EXPLORER AND DOWNLOAD
# ============================================================

st.divider()
st.markdown('<p class="eyebrow">LISTING EXPLORER</p>', unsafe_allow_html=True)
st.subheader("Inspect matching properties")
st.caption("Review the records behind the charts or download the filtered dataset.")

search_term = st.text_input(
    "Search within visible property records",
    placeholder="Search by sector or property type...",
)

table_df = filtered.copy()
if search_term.strip():
    search_mask = (
        table_df.astype(str)
        .apply(lambda col: col.str.contains(search_term, case=False, na=False))
        .any(axis=1)
    )
    table_df = table_df[search_mask]

st.caption(f"{len(table_df):,} matching records in the table.")
st.dataframe(
    table_df,
    use_container_width=True,
    hide_index=True,
)

csv_data = table_df.to_csv(index=False).encode("utf-8")
st.download_button(
    "⬇️ Download filtered properties (CSV)",
    data=csv_data,
    file_name="filtered_real_estate_properties.csv",
    mime="text/csv",
    use_container_width=True,
)


# ============================================================
# 14. FOOTER
# ============================================================

st.divider()
st.caption("Real Estate Analytics · Gurgaon")

