# Real Estate Intelligence Platform

A data-driven real estate application designed to help users explore the
property market, estimate property prices, and discover apartments based
on location and property similarity.

The platform brings together three core capabilities:

-   **Price Prediction** -- estimate a property's price using its
    characteristics.
-   **Market Analytics** -- explore market patterns and property data
    through interactive visualizations.
-   **Apartment Recommendations** -- find properties near a selected
    landmark and discover similar apartments within a chosen distance.

------------------------------------------------------------------------

## Table of Contents

-   [Overview](#overview)
-   [Key Features](#key-features)
-   [How the Platform Works](#how-the-platform-works)
-   [Technology Stack](#technology-stack)
-   [Project Structure](#project-structure)
-   [Getting Started](#getting-started)
-   [Running the Application](#running-the-application)
-   [Application Modules](#application-modules)
-   [Data and Model Files](#data-and-model-files)
-   [Notes](#notes)

------------------------------------------------------------------------

## Overview

Finding a suitable property involves more than comparing listing prices.
Buyers may also need to understand local market trends, estimate a
reasonable price, and identify properties close to important locations.

This application uses data science and machine learning techniques to
make these tasks easier through an interactive web interface.

The project focuses on data cleaning, merging, feature engineering,
exploratory data analysis, model development, and recommendation-system
development using real estate listing data.

The application is focused on the Gurgaon real estate market.

## Key Features

### 1. Property Price Prediction

Estimate the price of a property by providing relevant details, such as:

-   Property type
-   Sector or location
-   Number of bedrooms and bathrooms
-   Balcony details
-   Age of possession
-   Built-up area
-   Furnishing type
-   Luxury category
-   Floor category
-   Additional room indicators

The application passes the submitted property details through a trained
preprocessing and prediction pipeline and displays the estimated price.

### 2. Real Estate Market Analytics

Explore the property dataset through interactive visualizations and
summary statistics.

The analytics module includes visual exploration such as:

-   Price and price-per-square-foot analysis
-   Sector-wise comparisons
-   Property distribution and category analysis
-   Geographical visualizations, where location coordinates are
    available
-   Amenity-related word clouds
-   Interactive data exploration

The available charts depend on the columns present in the processed
dataset.

### 3. Apartment Recommendations

Discover apartments around a selected landmark.

The recommendation workflow allows a user to:

1.  Select a landmark.
2.  Choose a search radius in kilometres.
3.  View properties located within that radius.
4.  Select a preferred property.
5.  Receive similar-property recommendations from the properties found
    within the selected radius.

The recommender combines three similarity matrices using the following
weights:

  Similarity matrix     Weight
  ------------------- --------
  `cosine_sim1`            0.5
  `cosine_sim2`            0.8
  `cosine_sim3`            1.0

The combined similarity score is used to rank candidate properties. The
selected property itself is excluded from its recommendations.

------------------------------------------------------------------------

## How the Platform Works

The project workflow consists of the following stages.

### 1. Data Cleaning and Merging

The collected data was cleaned to address missing values and
inconsistencies. House and flat data was brought together into a unified
dataset.

### 2. Feature Engineering

Additional features were created to make property records more
informative. These included:

-   Additional-room indicators
-   Area and area-type information
-   Age of possession
-   Furnishing details
-   Luxury score or category

### 3. Exploratory Data Analysis

Univariate and multivariate analysis was used to understand
distributions, relationships, and patterns in the dataset. Pandas
Profiling was also used to inspect the data.

### 4. Outlier Handling and Missing-Value Imputation

Outliers were identified and handled. Missing values in important
fields, including area and bedroom information, were addressed using
suitable imputation techniques.

### 5. Feature Selection

Several feature-selection approaches were explored:

-   Correlation analysis
-   Random Forest and Gradient Boosting feature importance
-   Permutation importance
-   LASSO
-   Recursive Feature Elimination (RFE)
-   SHAP-based analysis

### 6. Model Comparison and Price Prediction

Multiple regression algorithms were compared during model selection:

-   Linear Regression
-   Support Vector Regression (SVR)
-   Random Forest Regressor
-   Multi-layer Perceptron (MLP)
-   LASSO Regression
-   Ridge Regression
-   Gradient Boosting Regressor
-   Decision Tree Regressor
-   K-Nearest Neighbors Regressor
-   ElasticNet Regression

A preprocessing and prediction pipeline was developed and integrated
into the Streamlit application.

### 7. Recommendation System

Three similarity-based recommendation components were developed around
facilities, price details, and location advantages. The application
combines the saved similarity matrices to generate recommendations.

------------------------------------------------------------------------

## Technology Stack

  Area                                  Technologies
  ------------------------------------- -------------------------------------------
  Programming language                  Python
  Data manipulation                     Pandas, NumPy
  Visualization                         Plotly, Matplotlib, Seaborn, WordCloud
  Machine learning                      Scikit-learn
  Explainability and feature analysis   SHAP
  Statistical analysis                  Statsmodels
  Web application                       Streamlit
  Web scraping and parsing              Requests, BeautifulSoup, lxml
  Similarity matching                   Scikit-learn cosine similarity, RapidFuzz
  Model and data persistence            Pickle

The exact dependencies and versions used by the application should be
taken from the project's `requirements.txt`.

------------------------------------------------------------------------

## Project Structure

The application files are organized as follows:

``` text
Real_Estate_Project/
│
├── apps/
│   ├── home.py
│   ├── df.pkl
│   │
│   ├── data/
│   │   ├── data_viz1.csv
│   │   ├── feature_text.pkl
│   │   ├── location_df.pkl
│   │   ├── cosine_sim1.pkl
│   │   ├── cosine_sim2.pkl
│   │   └── cosine_sim3.pkl
│   │
│   └── pages/
│       ├── analysis_app.py
│       ├── price_predictor.py
│       └── recommend_appartments.py
│
├── models/
│   └── pipeline.pkl
│
├── requirements.txt
└── README.md
```

**Note:** This structure reflects the files used by the application.
Keep the filenames and relative locations consistent with the paths
referenced in the Python files. Your local project may contain
additional notebooks, raw datasets, or supporting files.

------------------------------------------------------------------------

## Getting Started

### Prerequisites

-   Python installed on your system.
-   pip for installing Python packages.
-   The project data files and saved model files in the expected
    directories.

Python 3.12 is a reasonable environment to start with. Because saved
scikit-learn pipelines can depend on the version used when they were
created, use a compatible scikit-learn version when loading the model.

### 1. Clone the repository

``` bash
git clone https://github.com/Shivam760/Real_Estate_Project.git
cd Real_Estate_Project
```

Replace `https://github.com/Shivam760/Real_Estate_Project.git` with your repository URL.

### 2. Create a virtual environment

**Windows (PowerShell):**

``` powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

``` bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

``` bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Check the required files

Before starting the application, make sure the data and model files
exist in the locations shown in [Project Structure](#project-structure).

In particular, the application expects the following saved files:

-   `apps/df.pkl`
-   `apps/data/data_viz1.csv`
-   `apps/data/feature_text.pkl`
-   `apps/data/location_df.pkl`
-   `apps/data/cosine_sim1.pkl`
-   `apps/data/cosine_sim2.pkl`
-   `apps/data/cosine_sim3.pkl`
-   `models/pipeline.pkl`

Not every page uses every file. Each page needs its own required files
to be present.

------------------------------------------------------------------------

## Running the Application

Run the homepage from the project root:

``` bash
streamlit run apps/home.py
```

The homepage acts as the entry point to the application. Use the sidebar
to navigate between the available modules.

### Shared appearance setting

The application is designed to use a shared light/dark appearance
setting in the sidebar. The selected theme should remain consistent
while navigating between the homepage, analytics, prediction, and
recommendation pages.

------------------------------------------------------------------------

## Application Modules

  ---------------------------------------------------------------------------
  File                                    Responsibility
  --------------------------------------- -----------------------------------
  `apps/home.py`                          Main landing page and application
                                          navigation

  `apps/pages/analysis_app.py`            Real estate market analytics

  `apps/pages/price_predictor.py`         Property price prediction

  `apps/pages/recommend_appartments.py`   Nearby-property discovery and
                                          similar-apartment recommendations
  ---------------------------------------------------------------------------

------------------------------------------------------------------------

## Data and Model Files

The application loads processed datasets and serialized objects from
local files.

-   **CSV files** contain tabular data used by the analytics module.
-   **Pickle files (`.pkl`)** store processed data, feature
    representations, similarity matrices, and the trained prediction
    pipeline.

Pickle files should only be loaded from trusted sources. They are
Python-serialized objects and should not be treated as safe input from
unknown sources.

Raw datasets and intermediate notebooks may be maintained separately
from the files required to run the application.

------------------------------------------------------------------------

## Notes

-   This project is intended to provide data-driven assistance and
    exploratory insights. Predicted prices and similarity scores should
    not be treated as guaranteed outcomes.
-   Property prices can change with market conditions, listing updates,
    and property-specific factors that may not be represented in the
    dataset.
-   Recommendation quality depends on the quality of the underlying
    property data and similarity matrices.
-   Keep large datasets, credentials, and environment-specific
    configuration out of public repositories unless you have verified
    that they can be shared.

------------------------------------------------------------------------

## Future Improvements

Potential areas for further development include:

-   Refreshing the property dataset regularly.
-   Improving landmark-name standardization and duplicate detection.
-   Adding more property filters to the recommendation workflow.
-   Evaluating and monitoring prediction performance on newer data.
-   Preparing deployment configuration and application monitoring.

------------------------------------------------------------------------

**Real Estate Intelligence Platform**\
*Explore properties. Understand the market. Make informed decisions.*
