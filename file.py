import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

print("Libraries imported successfully!")

from google.colab import files

uploaded = files.upload()


import pandas as pd

# Load uploaded Netflix dataset
df = pd.read_csv("netflix1.csv")

# Display first 5 rows
df.head()

# ======================================
# NETFLIX EDA PROJECT
# STEP 1: IMPORT LIBRARIES
# ======================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go

import warnings
warnings.filterwarnings('ignore')

# Display settings
pd.set_option('display.max_columns', None)

# Chart design
sns.set_theme(style="darkgrid")

print("All libraries imported successfully!")
print("Netflix EDA Project Started")


# ======================================
# STEP 2: UPLOAD NETFLIX DATASET
# ======================================

from google.colab import files
from io import BytesIO
import zipfile

uploaded = files.upload()

# Find CSV file
csv_files = []

for filename, content in uploaded.items():

    if filename.endswith('.csv'):
        csv_files.append((filename, BytesIO(content)))

    elif filename.endswith('.zip'):
        archive = zipfile.ZipFile(BytesIO(content))

        for item in archive.namelist():
            if item.lower().endswith('.csv'):
                csv_files.append(
                    (item, BytesIO(archive.read(item)))
                )

if not csv_files:
    raise ValueError("No CSV file found. Please upload CSV or ZIP.")

print("Available CSV files:")

for i, (name, _) in enumerate(csv_files):
    print(i, name)

# Load first CSV
df = pd.read_csv(csv_files[0][1])

print("\nDataset uploaded successfully!")
print("Selected file:", csv_files[0][0])


# ======================================
# STEP 3: BASIC DATASET INFORMATION
# ======================================

print("DATASET SHAPE:")
print(df.shape)

print("\nFIRST 5 RECORDS:")
display(df.head())

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

print("\nDATA TYPES:")
print(df.dtypes)

print("\nDATASET INFORMATION:")
df.info()


# ======================================
# STEP 4: DATA QUALITY CHECK
# ======================================

print("MISSING VALUES:")
display(df.isnull().sum())

print("\nTOTAL MISSING VALUES:")
print(df.isnull().sum().sum())

print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

print("\nUNIQUE VALUES IN EACH COLUMN:")
display(df.nunique())

# ==========================================
# PHASE 1: IMPORT REQUIRED LIBRARIES
# ==========================================

import pandas as pd
import numpy as np

import matplotlib.pyplot as plt
import seaborn as sns

import plotly.express as px
import plotly.graph_objects as go

import ipywidgets as widgets
from IPython.display import display, clear_output

import warnings
warnings.filterwarnings("ignore")

# Display settings
pd.set_option("display.max_columns", None)

# Chart settings
sns.set_theme(style="darkgrid")

print("All libraries imported successfully!")
print("Netflix EDA Project Started!")

# ==========================================
# PHASE 1: UPLOAD DATASET
# ==========================================

from google.colab import files
from io import BytesIO
import zipfile

uploaded = files.upload()

csv_files = []

for filename, content in uploaded.items():

    if filename.lower().endswith(".csv"):
        csv_files.append((filename, BytesIO(content)))

    elif filename.lower().endswith(".zip"):

        archive = zipfile.ZipFile(BytesIO(content))

        for item in archive.namelist():

            if item.lower().endswith(".csv"):
                csv_files.append(
                    (item, BytesIO(archive.read(item)))
                )

if not csv_files:
    raise ValueError("Please upload a CSV or ZIP containing a CSV.")

print("CSV files found:")

for i, (name, _) in enumerate(csv_files):
    print(i, name)

# Load the first CSV
df = pd.read_csv(csv_files[0][1])

print("\nDataset loaded successfully!")
print("Selected file:", csv_files[0][0])

# ==========================================
# PHASE 1: DATASET EXPLORATION
# ==========================================

print("DATASET SHAPE:", df.shape)

print("\nFIRST FIVE RECORDS:")
display(df.head())

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

print("\nDATA TYPES:")
print(df.dtypes)

print("\nDATASET INFORMATION:")
df.info()

print("\nSTATISTICAL SUMMARY:")
display(df.describe(include="all").T)


# ==========================================
# PHASE 2: MISSING VALUE ANALYSIS
# ==========================================

print("Missing values in each column:")

missing_values = df.isnull().sum()

display(missing_values)

print("\nTotal missing values:",
      df.isnull().sum().sum())

# Percentage of missing values
missing_percentage = (
    df.isnull().mean() * 100
).round(2)

print("\nMissing value percentage:")
display(missing_percentage)


# ==========================================
# PHASE 2: DUPLICATE ANALYSIS
# ==========================================

print("Total duplicate rows:", df.duplicated().sum())

print("Unique show IDs:",
      df["show_id"].nunique()
      if "show_id" in df.columns else "Column unavailable")



# ==========================================
# PHASE 2: DATA CLEANING
# ==========================================

df_clean = df.copy()

# Remove duplicate rows
df_clean = df_clean.drop_duplicates()

# Remove duplicate IDs if show_id exists
if "show_id" in df_clean.columns:
    df_clean = df_clean.drop_duplicates(
        subset=["show_id"],
        keep="first"
    )

# Fill missing text values
text_columns = df_clean.select_dtypes(
    include=["object", "string"]
).columns

for col in text_columns:

    if col not in ["rating"]:
        df_clean[col] = df_clean[col].fillna("Unknown")

# Convert date_added
if "date_added" in df_clean.columns:

    df_clean["date_added"] = pd.to_datetime(
        df_clean["date_added"],
        errors="coerce"
    )

# Create numerical duration column
if "duration" in df_clean.columns:

    df_clean["duration_value"] = pd.to_numeric(
        df_clean["duration"].str.extract(
            r"(\d+)"
        )[0],
        errors="coerce"
    )

# Create date analysis columns
if "date_added" in df_clean.columns:

    df_clean["added_year"] = (
        df_clean["date_added"].dt.year
    )

    df_clean["added_month"] = (
        df_clean["date_added"].dt.month_name()
    )

print("Data cleaning completed!")

print("Original dataset:", df.shape)
print("Cleaned dataset:", df_clean.shape)

display(df_clean.head())


# ==========================================
# PHASE 2: CLEANING VERIFICATION
# ==========================================

print("Remaining duplicate rows:",
      df_clean.duplicated().sum())

print("\nRemaining missing values:")
display(df_clean.isnull().sum())

print("\nCleaned dataset information:")
df_clean.info()


# ==========================================
# PHASE 2: BEFORE AND AFTER COMPARISON
# ==========================================

comparison = pd.DataFrame({
    "Metric": [
        "Total Rows",
        "Total Columns",
        "Missing Values",
        "Duplicate Rows"
    ],

    "Before Cleaning": [
        df.shape[0],
        df.shape[1],
        df.isnull().sum().sum(),
        df.duplicated().sum()
    ],

    "After Cleaning": [
        df_clean.shape[0],
        df_clean.shape[1],
        df_clean.isnull().sum().sum(),
        df_clean.duplicated().sum()
    ]
})

display(comparison)


# ==========================================
# PHASE 3: KPI ANALYSIS
# ==========================================

total_titles = len(df_clean)

total_movies = (
    df_clean["type"].eq("Movie").sum()
    if "type" in df_clean.columns else 0
)

total_tv_shows = (
    df_clean["type"].eq("TV Show").sum()
    if "type" in df_clean.columns else 0
)

total_countries = (
    df_clean["country"].nunique()
    if "country" in df_clean.columns else 0
)

total_genres = (
    df_clean["listed_in"].nunique()
    if "listed_in" in df_clean.columns else 0
)

print("NETFLIX DATASET OVERVIEW")
print("--------------------------------")

print("Total Titles:", total_titles)
print("Total Movies:", total_movies)
print("Total TV Shows:", total_tv_shows)
print("Total Countries:", total_countries)
print("Unique Genre Entries:", total_genres)


# ==========================================
# PHASE 3: MOVIES VS TV SHOWS
# ==========================================

type_count = df_clean["type"].value_counts().reset_index()

type_count.columns = ["Content Type", "Count"]

fig = px.pie(
    type_count,
    names="Content Type",
    values="Count",
    title="Movies vs TV Shows Distribution",
    hole=0.45,
    color_discrete_sequence=["#E50914", "#831010"]
)

fig.update_layout(
    template="plotly_dark",
    title_x=0.5
)

fig.show()


# ==========================================
# PHASE 3: COUNTRY ANALYSIS
# ==========================================

country_data = df_clean[
    df_clean["country"] != "Unknown"
].copy()

country_data["country"] = (
    country_data["country"].str.split(",")
)

country_data = country_data.explode("country")

country_data["country"] = (
    country_data["country"].str.strip()
)

top_countries = (
    country_data["country"]
    .value_counts()
    .head(10)
    .reset_index()
)

top_countries.columns = ["Country", "Titles"]

fig = px.bar(
    top_countries.sort_values("Titles"),
    x="Titles",
    y="Country",
    orientation="h",
    title="Top 10 Content-Producing Countries",
    color="Titles",
    color_continuous_scale="Reds"
)

fig.update_layout(
    template="plotly_dark",
    title_x=0.5
)

fig.show()


# ==========================================
# PHASE 3: GENRE ANALYSIS
# ==========================================

genre_data = df_clean[
    df_clean["listed_in"] != "Unknown"
].copy()

genre_data["listed_in"] = (
    genre_data["listed_in"].str.split(",")
)

genre_data = genre_data.explode("listed_in")

genre_data["listed_in"] = (
    genre_data["listed_in"].str.strip()
)

top_genres = (
    genre_data["listed_in"]
    .value_counts()
    .head(10)
    .reset_index()
)

top_genres.columns = ["Genre", "Titles"]

fig = px.bar(
    top_genres,
    x="Genre",
    y="Titles",
    title="Top 10 Netflix Genres",
    color="Titles",
    color_continuous_scale="Reds"
)

fig.update_layout(
    template="plotly_dark",
    title_x=0.5,
    xaxis_tickangle=-35
)

fig.show()


# ==========================================
# PHASE 3: YEAR-WISE ANALYSIS
# ==========================================

year_data = (
    df_clean[
        pd.to_numeric(
            df_clean["release_year"],
            errors="coerce"
        ).notna()
    ]
    .copy()
)

year_data["release_year"] = (
    pd.to_numeric(year_data["release_year"])
)

year_count = (
    year_data.groupby("release_year")
    .size()
    .reset_index(name="Total Titles")
)

fig = px.line(
    year_count,
    x="release_year",
    y="Total Titles",
    markers=True,
    title="Netflix Content by Release Year",
    color_discrete_sequence=["#E50914"]
)

fig.update_layout(
    template="plotly_dark",
    title_x=0.5
)

fig.show()


# ==========================================
# PHASE 3: CONTENT RATINGS
# ==========================================

rating_data = df_clean[
    df_clean["rating"].notna()
]

rating_count = (
    rating_data["rating"]
    .value_counts()
    .head(15)
    .reset_index()
)

rating_count.columns = ["Rating", "Count"]

fig = px.bar(
    rating_count,
    x="Rating",
    y="Count",
    title="Netflix Content Rating Distribution",
    color="Count",
    color_continuous_scale="Reds"
)

fig.update_layout(
    template="plotly_dark",
    title_x=0.5
)

fig.show()


# ==========================================
# PHASE 3: MOVIE DURATION
# ==========================================

movie_data = df_clean[
    df_clean["type"] == "Movie"
].copy()

movie_data["duration_value"] = pd.to_numeric(
    movie_data["duration"].str.extract(
        r"(\d+)"
    )[0],
    errors="coerce"
)

fig = px.histogram(
    movie_data.dropna(subset=["duration_value"]),
    x="duration_value",
    nbins=30,
    title="Distribution of Movie Durations",
    labels={"duration_value": "Duration (Minutes)"},
    color_discrete_sequence=["#E50914"]
)

fig.update_layout(
    template="plotly_dark",
    title_x=0.5
)

fig.show()


# ==========================================
# PHASE 3: CORRELATION HEATMAP
# ==========================================

numeric_data = df_clean.select_dtypes(
    include=np.number
)

if numeric_data.shape[1] >= 2:

    correlation = numeric_data.corr()

    plt.figure(figsize=(10, 6))

    sns.heatmap(
        correlation,
        annot=True,
        cmap="Reds",
        fmt=".2f"
    )

    plt.title("Netflix Dataset Correlation Heatmap")

    plt.show()

else:
    print("Not enough numerical columns for correlation.")


# ==========================================
# PHASE 4: ENABLE INTERACTIVE WIDGETS
# ==========================================

from google.colab import output

output.enable_custom_widget_manager()

print("Interactive widgets enabled!")

# ==========================================
# PHASE 4: CREATE DASHBOARD FILTERS
# ==========================================

# Content type options
type_options = ["All"] + sorted(
    df_clean["type"].dropna().unique().tolist()
)

# Year options
year_options = ["All"] + sorted(
    df_clean["release_year"]
    .dropna()
    .astype(int)
    .unique()
    .tolist(),
    reverse=True
)

# Country options
country_list = []

if "country" in df_clean.columns:

    for value in df_clean["country"].dropna():

        if value != "Unknown":
            country_list.extend(
                [x.strip() for x in value.split(",")]
            )

country_options = ["All"] + sorted(set(country_list))

# Create widgets
type_filter = widgets.Dropdown(
    options=type_options,
    value="All",
    description="Content:"
)

year_filter = widgets.Dropdown(
    options=year_options,
    value="All",
    description="Year:"
)

country_filter = widgets.Dropdown(
    options=country_options,
    value="All",
    description="Country:"
)

chart_filter = widgets.Dropdown(
    options=[
        "Content Distribution",
        "Release Year Trend",
        "Content Ratings",
        "Movie Duration"
    ],
    description="Chart:"
)

print("Dashboard filters created!")

# ==========================================
# PHASE 4: INTERACTIVE DASHBOARD
# ==========================================

def create_dashboard(content, year, country, chart):

    # Start with cleaned data
    filtered = df_clean.copy()

    # Content type filter
    if content != "All":
        filtered = filtered[
            filtered["type"] == content
        ]

    # Release year filter
    if year != "All":
        filtered = filtered[
            filtered["release_year"] == year
        ]

    # Country filter
    if country != "All":

        filtered = filtered[
            filtered["country"].str.contains(
                country,
                case=False,
                regex=False,
                na=False
            )
        ]

    # KPI values
    total = len(filtered)

    movies = (
        filtered["type"].eq("Movie").sum()
    )

    shows = (
        filtered["type"].eq("TV Show").sum()
    )

    print("=" * 50)
    print("       NETFLIX INTERACTIVE DASHBOARD")
    print("=" * 50)

    print("Total Titles:", total)
    print("Movies:", movies)
    print("TV Shows:", shows)

    if total == 0:
        print("No data available for these filters.")
        return

    # Chart 1: Content Distribution
    if chart == "Content Distribution":

        counts = (
            filtered["type"]
            .value_counts()
            .reset_index()
        )

        counts.columns = ["Type", "Count"]

        fig = px.pie(
            counts,
            names="Type",
            values="Count",
            hole=0.45,
            title="Content Distribution",
            color_discrete_sequence=[
                "#E50914", "#831010"
            ]
        )

    # Chart 2: Release Year Trend
    elif chart == "Release Year Trend":

        year_counts = (
            filtered.groupby("release_year")
            .size()
            .reset_index(name="Titles")
        )

        fig = px.line(
            year_counts,
            x="release_year",
            y="Titles",
            markers=True,
            title="Release Year Trend",
            color_discrete_sequence=["#E50914"]
        )

    # Chart 3: Content Ratings
    elif chart == "Content Ratings":

        counts = (
            filtered["rating"]
            .dropna()
            .value_counts()
            .reset_index()
        )

        counts.columns = ["Rating", "Count"]

        fig = px.bar(
            counts,
            x="Rating",
            y="Count",
            title="Content Rating Analysis",
            color="Count",
            color_continuous_scale="Reds"
        )

    # Chart 4: Movie Duration
    elif chart == "Movie Duration":

        movies_data = filtered[
            filtered["type"] == "Movie"
        ].copy()

        movies_data["duration_value"] = pd.to_numeric(
            movies_data["duration"]
            .str.extract(r"(\d+)")[0],
            errors="coerce"
        )

        movies_data = movies_data.dropna(
            subset=["duration_value"]
        )

        fig = px.histogram(
            movies_data,
            x="duration_value",
            nbins=25,
            title="Movie Duration Distribution",
            color_discrete_sequence=["#E50914"]
        )

    fig.update_layout(
        template="plotly_dark",
        title_x=0.5,
        height=450
    )

    fig.show()


# Connect controls to dashboard
dashboard_output = widgets.interactive_output(
    create_dashboard,
    {
        "content": type_filter,
        "year": year_filter,
        "country": country_filter,
        "chart": chart_filter
    }
)

# Display dashboard
filter_box = widgets.VBox([
    widgets.HTML(
        "<h2 style='color:#E50914'>NETFLIX ANALYTICS DASHBOARD</h2>"
    ),
    type_filter,
    year_filter,
    country_filter,
    chart_filter
])

display(filter_box, dashboard_output)

# ==========================================
# PHASE 4: AUTOMATIC DATA INSIGHTS
# ==========================================

print("NETFLIX DATASET - KEY INSIGHTS")
print("=" * 45)

content_counts = df_clean["type"].value_counts()

if len(content_counts) > 0:

    print(
        "Most common content type:",
        content_counts.idxmax()
    )

    print(
        "Number of titles:",
        content_counts.max()
    )

# Most common rating
if "rating" in df_clean.columns:

    ratings = df_clean["rating"].dropna()

    if len(ratings) > 0:
        print(
            "Most common rating:",
            ratings.mode().iloc[0]
        )

# Most common release year
if "release_year" in df_clean.columns:

    years = pd.to_numeric(
        df_clean["release_year"],
        errors="coerce"
    ).dropna()

    if len(years) > 0:
        print(
            "Most frequent release year:",
            int(years.mode().iloc[0])
        )

# Most common genre
if "listed_in" in df_clean.columns:

    genres = (
        df_clean["listed_in"]
        .dropna()
        .str.split(",")
        .explode()
        .str.strip()
    )

    genres = genres[genres != "Unknown"]

    if len(genres) > 0:
        print(
            "Most common genre:",
            genres.value_counts().index[0]
        )

print("=" * 45)

# ==========================================
# PHASE 5: EXPORT CLEANED DATA
# ==========================================

from google.colab import files

df_clean.to_csv(
    "Netflix_Cleaned_Dataset.csv",
    index=False
)

files.download("Netflix_Cleaned_Dataset.csv")

print("Cleaned dataset exported!")

# ==========================================
# PHASE 5: EXPORT ANALYSIS SUMMARY
# ==========================================

summary = pd.DataFrame({
    "Metric": [
        "Total Titles",
        "Total Movies",
        "Total TV Shows",
        "Total Countries",
        "Total Missing Values",
        "Total Duplicate Rows"
    ],

    "Value": [
        len(df_clean),
        (df_clean["type"] == "Movie").sum(),
        (df_clean["type"] == "TV Show").sum(),
        df_clean["country"].nunique(),
        df_clean.isnull().sum().sum(),
        df_clean.duplicated().sum()
    ]
})

display(summary)

summary.to_csv(
    "Netflix_Analysis_Summary.csv",
    index=False
)

files.download("Netflix_Analysis_Summary.csv")

# =====================================================
# NETFLIX EDA PROJECT - 8 PAGE PRESENTATION PDF
# =====================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.backends.backend_pdf import PdfPages
from google.colab import files
import textwrap

# Check dataset
if 'df' not in globals():
    raise ValueError("Please upload and load your Netflix CSV first.")

data = df.copy()

# Netflix presentation theme
BG = "#101010"
RED = "#E50914"
WHITE = "#FFFFFF"
GREY = "#BDBDBD"

plt.rcParams["font.family"] = "DejaVu Sans"

# Detect available columns
cols = {c.lower().strip(): c for c in data.columns}

def getcol(name):
    return cols.get(name)

type_col = getcol("type")
year_col = getcol("release_year")
rating_col = getcol("rating")
country_col = getcol("country")
genre_col = getcol("listed_in")
title_col = getcol("title")

total_rows, total_cols = data.shape
missing = int(data.isnull().sum().sum())
duplicates = int(data.duplicated().sum())

def new_slide(title, subtitle="NETFLIX DATA ANALYSIS PROJECT"):
    fig = plt.figure(figsize=(13.33, 7.5), facecolor=BG)
    fig.text(0.06, 0.91, title, color=WHITE,
             fontsize=25, weight="bold")
    fig.text(0.06, 0.85, subtitle, color=RED, fontsize=10)
    fig.text(0.06, 0.035, "NETFLIX EDA PROJECT",
             color=GREY, fontsize=9)
    fig.text(0.91, 0.035, "2026", color=GREY, fontsize=9)
    return fig

def add_text(fig, x, y, text, size=14, color=WHITE,
             weight="normal", width=65):
    wrapped = "\n".join(textwrap.wrap(str(text), width=width))
    fig.text(x, y, wrapped, color=color, fontsize=size,
             weight=weight, va="top", linespacing=1.6)

def add_chart(fig, position, plot_func):
    ax = fig.add_axes(position, facecolor="#202020")
    ax.tick_params(colors=WHITE)
    ax.xaxis.label.set_color(WHITE)
    ax.yaxis.label.set_color(WHITE)
    ax.title.set_color(WHITE)
    for spine in ax.spines.values():
        spine.set_color("#555555")
    plot_func(ax)
    return ax

pdf_name = "Netflix_EDA_Project_Presentation.pdf"

with PdfPages(pdf_name) as pdf:

    # PAGE 1: TITLE
    fig = plt.figure(figsize=(13.33, 7.5), facecolor=BG)
    fig.text(0.07, 0.76, "NETFLIX", color=RED,
             fontsize=48, weight="bold")
    fig.text(0.07, 0.62, "DATA ANALYSIS", color=WHITE,
             fontsize=34, weight="bold")
    fig.text(0.07, 0.52, "& EXPLORATORY DATA ANALYSIS",
             color=WHITE, fontsize=23, weight="bold")
    fig.text(0.07, 0.38,
             "An Exploratory Data Analysis Project using Python",
             color=GREY, fontsize=17)
    fig.text(0.07, 0.20,
             "Presented by: YOUR NAME\n"
             "Course: BCA - AI & Data Science\n"
             "Roll Number: YOUR ROLL NUMBER",
             color=WHITE, fontsize=14, linespacing=1.8)
    fig.text(0.07, 0.07, "PROJECT PRESENTATION",
             color=RED, fontsize=12, weight="bold")
    pdf.savefig(fig)
    plt.close(fig)

    # PAGE 2: INTRODUCTION & OBJECTIVES
    fig = new_slide("Introduction & Project Objectives")
    add_text(fig, 0.07, 0.74,
             "INTRODUCTION\n"
             "This project explores the Netflix titles dataset "
             "using Exploratory Data Analysis (EDA). "
             "It uses Python libraries to understand content "
             "types, release years, ratings, countries and genres.",
             15, width=65)
    add_text(fig, 0.07, 0.43,
             "PROJECT OBJECTIVES\n"
             "1. Understand the Netflix dataset.\n"
             "2. Examine data quality and missing values.\n"
             "3. Analyze movies and TV shows.\n"
             "4. Study release-year and rating patterns.\n"
             "5. Visualize content distribution.\n"
             "6. Extract meaningful insights from data.",
             14, width=65)
    pdf.savefig(fig)
    plt.close(fig)

    # PAGE 3: DATASET DESCRIPTION
    fig = new_slide("Dataset Description")
    cards = [
        ("TOTAL RECORDS", f"{total_rows:,}"),
        ("TOTAL COLUMNS", str(total_cols)),
        ("MISSING VALUES", f"{missing:,}"),
        ("DUPLICATES", f"{duplicates:,}")
    ]

    for i, (label, value) in enumerate(cards):
        x = 0.07 + i * 0.225
        fig.text(x, 0.69, value, fontsize=30,
                 color=RED, weight="bold")
        fig.text(x, 0.61, label, fontsize=11, color=WHITE)

    add_text(fig, 0.07, 0.48,
             "DATASET FEATURES\n" +
             ", ".join(map(str, data.columns)) +
             "\n\nThe dataset contains information about Netflix "
             "titles, including content type, title, director, "
             "country, release year, rating, duration and genre "
             "where available.",
             13, width=90)
    pdf.savefig(fig)
    plt.close(fig)

    # PAGE 4: DATA CLEANING
    fig = new_slide("Data Cleaning & Preprocessing")
    add_text(fig, 0.07, 0.74,
             "DATA QUALITY CHECKS\n"
             f"• Total missing values: {missing}\n"
             f"• Duplicate records: {duplicates}\n"
             f"• Rows examined: {total_rows}\n"
             f"• Columns examined: {total_cols}\n\n"
             "PREPROCESSING ACTIVITIES\n"
             "• Checked column data types.\n"
             "• Inspected missing values.\n"
             "• Checked duplicate records.\n"
             "• Reviewed categorical and numerical columns.\n"
             "• Prepared data for visualization.\n\n"
             "Note: These are inspection results. "
             "Cleaning actions should only be reported if performed.",
             14, width=75)
    pdf.savefig(fig)
    plt.close(fig)

    # PAGE 5: CONTENT TYPE ANALYSIS
    fig = new_slide("Exploratory Data Analysis")

    if type_col:
        counts = data[type_col].value_counts()

        def plot_type(ax):
            counts.plot(kind="bar", ax=ax, color=[RED, "#777777"])
            ax.set_title("Movies vs TV Shows")
            ax.set_xlabel("Content Type")
            ax.set_ylabel("Number of Titles")
            ax.tick_params(axis="x", rotation=0)

        add_chart(fig, [0.10, 0.18, 0.48, 0.55], plot_type)

        add_text(fig, 0.65, 0.67,
                 "CONTENT TYPE ANALYSIS\n" +
                 "\n".join(f"{k}: {v:,}" for k, v in counts.items()) +
                 "\n\nThis analysis compares the number "
                 "of movies and TV shows in the dataset.",
                 14, width=35)
    else:
        add_text(fig, 0.1, 0.65,
                 "Content type column was not found. "
                 "Check the dataset column names.", 15)

    pdf.savefig(fig)
    plt.close(fig)

    # PAGE 6: YEAR AND RATING ANALYSIS
    fig = new_slide("Release Year & Rating Analysis")

    if year_col:
        years = pd.to_numeric(data[year_col], errors="coerce").dropna()
        year_counts = years.value_counts().sort_index()

        def plot_year(ax):
            year_counts.plot(ax=ax, color=RED, linewidth=2)
            ax.set_title("Titles by Release Year")
            ax.set_xlabel("Release Year")
            ax.set_ylabel("Number of Titles")
        add_chart(fig, [0.08, 0.18, 0.52, 0.55], plot_year)

    if rating_col:
        rating_counts = data[rating_col].dropna().value_counts().head(10)

        def plot_rating(ax):
            rating_counts.sort_values().plot(
                kind="barh", ax=ax, color=RED)
            ax.set_title("Top Content Ratings")
            ax.set_xlabel("Number of Titles")
        add_chart(fig, [0.66, 0.18, 0.28, 0.55], plot_rating)

    pdf.savefig(fig)
    plt.close(fig)

    # PAGE 7: COUNTRY & GENRE ANALYSIS
    fig = new_slide("Country & Genre Analysis")

    if country_col:
        country_counts = (
            data[country_col].dropna()
            .str.split(",").explode().str.strip()
            .value_counts().head(10)
        )

        def plot_country(ax):
            country_counts.sort_values().plot(
                kind="barh", ax=ax, color=RED)
            ax.set_title("Top 10 Countries")
            ax.set_xlabel("Number of Titles")
        add_chart(fig, [0.08, 0.18, 0.38, 0.55], plot_country)

    if genre_col:
        genre_counts = (
            data[genre_col].dropna()
            .str.split(",").explode().str.strip()
            .value_counts().head(10)
        )

        def plot_genre(ax):
            genre_counts.sort_values().plot(
                kind="barh", ax=ax, color="#A83232")
            ax.set_title("Top 10 Genres")
            ax.set_xlabel("Number of Titles")
        add_chart(fig, [0.55, 0.18, 0.38, 0.55], plot_genre)

    pdf.savefig(fig)
    plt.close(fig)

    # PAGE 8: CONCLUSION & FUTURE SCOPE
    fig = new_slide("Conclusion & Future Scope")
    add_text(fig, 0.07, 0.75,
             "CONCLUSION\n"
             "This project demonstrates how Python can be used "
             "to explore and understand a real-world entertainment "
             "dataset. Data analysis and visualizations help "
             "identify patterns in content type, release years, "
             "ratings, countries and genres.\n\n"
             "FUTURE SCOPE\n"
             "• Add interactive filters and charts.\n"
             "• Explore trends over time.\n"
             "• Build a web-based dashboard.\n"
             "• Add advanced statistical analysis.\n"
             "• Explore machine learning applications.\n\n"
             "THANK YOU!\n"
             "Questions & Answers",
             15, width=75)
    pdf.savefig(fig)
    plt.close(fig)

print("8-page PDF presentation created successfully!")

# Download PDF
files.download(pdf_name)
