import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from streamlit_option_menu import option_menu
import base64
import matplotlib.patheffects as path_effects
import io

df = pd.read_csv("data/cleaned_netflix.csv")

with open("assets/netflix_banner.png", "rb") as image_file:
    banner_base64 = base64.b64encode(image_file.read()).decode()

with open("assets/netflix_N.png", "rb") as image_file:
    netflix_N_base64 = base64.b64encode(image_file.read()).decode()

with open("assets/netflix_wordmark.png", "rb") as image_file:
    netflix_wordmark_base64 = base64.b64encode(image_file.read()).decode()


st.set_page_config(
    page_title="Netflix Data Analysis Dashboard",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)


st.markdown(
    """
    <style>

    /* Main application background */
    .stApp {
        background-color: #080808;
        color: #ffffff;
    }

    /* Main content area */
    [data-testid="stMain"] {
        background-color: #080808;
    }

    /* Sidebar background */
    [data-testid="stSidebar"] {
        background-color: #050505;
        border-right: 1px solid #292929;
    }

    /* Sidebar content spacing */
    [data-testid="stSidebar"] [data-testid="stSidebarContent"] {
        padding-top: 0px !important;
    }

    [data-testid="stSidebar"] [data-testid="stSidebarUserContent"] {
        padding-top: 0px !important;
        margin-top: -55px !important;
    }

    /* Main page spacing */
    .block-container {
        padding-top: 8px !important;
        padding-left: 25px;
        padding-right: 25px;
        padding-bottom: 10px;
        max-width: 100%;
    }

    /* Main headings */
    h1, h2, h3, h4 {
        color: #ffffff !important;
        font-family: Arial, sans-serif;
        font-weight: 700;
    }

    /* Normal text */
    p, label, span {
        color: #eeeeee;
    }

    /* Remove Streamlit's top header background */
    header[data-testid="stHeader"] {
        background-color: transparent;
    }

    /* Hide Streamlit's default footer */
    footer {
        visibility: hidden;
    }

    /* Sidebar width */
    [data-testid="stSidebar"] {
        width: 295px !important;
        min-width: 295px !important;
    }


    /* Keep the sidebar within the screen */
    [data-testid="stSidebar"] {
        height: 100vh !important;
        overflow: hidden !important;
    }

    [data-testid="stSidebarContent"] {
        height: 100vh;
        overflow: hidden;
    }

    /* Reduce unnecessary vertical spacing */
    [data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
        gap: 0.45rem !important;
    }

    /* Compact navigation */
    [data-testid="stSidebar"] .nav-link {
        padding: 8px 12px !important;
        margin: 2px 0 !important;
        font-size: 15px !important;
    }

    /* Compact filter controls */
    [data-testid="stSidebar"] [data-testid="stSelectbox"] {
        margin-bottom: -8px !important;
    }

    [data-testid="stSidebar"] [data-testid="stSlider"] {
        margin-bottom: 0 !important;
    }

    /* Hide sidebar scrollbar */
    [data-testid="stSidebar"] ::-webkit-scrollbar {
        display: none !important;
    }


    /* Move divider and Filters section upward */
    [data-testid="stSidebar"] hr {
        margin-top: 4px !important;
        margin-bottom: 8px !important;
    }

    /* Filters heading spacing */
    [data-testid="stSidebar"] h3 {
        margin-top: 0 !important;
        margin-bottom: 8px !important;
    }

    /* Add breathing room between filter controls */
    [data-testid="stSidebar"] [data-testid="stSelectbox"] {
        margin-bottom: 18px !important;
    }

    /* Space before the Year Range label and slider */
    [data-testid="stSidebar"] [data-testid="stSlider"] {
        margin-top: 8px !important;
    }

    /* Give the filter heading a little more separation */
    [data-testid="stSidebar"] h3 {
        margin-bottom: 16px !important;
    }

    /* Compact dashboard header */
    .page-header {
        display: flex;
        align-items: center;
        position: relative;
        height: 76px;
        min-height: 76px;
        margin-top: -15px;
        margin-bottom: 12px;
        padding: 0 12px;
        overflow: hidden;
    }

    /* Red accent bar */
    .header-accent {
        width: 8px;
        height: 62px;
        background: #E50914;
        border-radius: 2px;
        margin-right: 16px;
        flex-shrink: 0;
    }

    /* Heading and subtitle */
    .header-text {
        position: relative;
        z-index: 2;
    }

    .header-text h1 {
        font-family: Arial, sans-serif;
        font-size: 38px !important;
        font-weight: 600 !important;
        line-height: 1.1 !important;
        margin: 0 !important;
        padding: 0 !important;
        color: #FFFFFF !important;
    }

    .header-text p {
        font-size: 15px !important;
        font-weight: 400 !important;
        line-height: 1.3 !important;
        margin: 3px 0 0 0 !important;
        padding: 0 !important;
        color: #E0E0E0 !important;
    }

    /* Netflix wordmark */
    .netflix-wordmark {
        margin-left: auto;
        align-self: flex-start;
        padding-top: 5px;
        font-family: Arial, sans-serif;
        font-size: 34px;
        font-weight: 900;
        letter-spacing: 1px;
        color: #E50914;
        z-index: 2;
    }

    /* Overview cinematic banner */
    .page-header {
        position: relative;
        min-height: 100px;
        padding: 4px 20px;
        margin-top: -35px;
        margin-bottom: 12px;
        background-image:
            linear-gradient(
                90deg,
                rgba(8, 8, 8, 0.98) 0%,
                rgba(8, 8, 8, 0.75) 42%,
                rgba(8, 8, 8, 0.25) 100%
            ),
            url("data:image/png;base64,BANNER_IMAGE_PLACEHOLDER");
        background-size: cover;
        background-position: center;
        border-radius: 10px;
    }
    .page-header h1 {
        font-size: 42px !important;
        font-weight: 700 !important;
        margin: 0 !important;
        line-height: 1.1 !important;
    }

    .page-header p {
        font-size: 17px !important;
        margin-top: 8px !important;
    }

    .header-accent {
        display: none;
    }

    .header-text {
        position: relative;
        z-index: 2;
    }

    .netflix-wordmark {
        position: absolute;
        right: 25px;
        top: 22px;
    }

    .netflix-wordmark img {
        width:145px;
        height:auto;
        object-fit:contain;
        display:block;
    }

    /* KPI CARD DESIGN */

    .kpi-card {
        position: relative;
        display: flex;
        align-items: center;
        gap: 28px;
        background: linear-gradient(120deg, #351516 0%, #191919 55%, #111111 100%);
        border: 1px solid #454545;
        border-radius: 14px;
        padding: 14px 18px;
        min-height: 100px;
        box-shadow: 0 4px 15px rgba(229, 9, 20, 0.12);
        overflow: hidden;
    }

    .kpi-label {
        color: #CCCCCC;
        font-size: 14px;
        font-weight: 600;
        margin-bottom: 5px;
    }

    .kpi-value {
        color: #FFFFFF;
        font-size: 30px;
        font-weight: 800;
        line-height: 1.1;
    }

    .kpi-icon {
        width: 90px;
        min-width: 90px;
        height: 65px;
        display: flex;
        align-items: center;
        justify-content: center;
    }

    .kpi-icon svg {
        width: 58px !important;
        height: 58px !important;
        display: block;
        fill: none;
        stroke-width: 3.5;
        stroke-linecap: round;
        stroke-linejoin: round;
    }

    .kpi-bottom-glow {
        position: absolute;
        bottom: 5px;
        left: 42%;
        width: 38%;
        height: 4px;
        background: #E50914;
        border-radius: 50%;
        box-shadow: 0 0 8px #E50914, 0 0 16px #E50914;
    }

    </style>
        """.replace("BANNER_IMAGE_PLACEHOLDER", banner_base64),
    unsafe_allow_html=True
)


st.sidebar.markdown(
f"""
<div style="display:flex; align-items:center; gap:8px; padding:4px 5px 22px 5px;">
<img src="data:image/png;base64,{netflix_N_base64}" style="width:42px; height:52px; object-fit:contain;">
<span style="color:#FFFFFF; font-family:Arial,sans-serif; font-size:20px; font-weight:700; line-height:1.2;">Netflix<br>Data Analysis</span>
</div>
""",
unsafe_allow_html=True
)


with st.sidebar:
    selected_page = option_menu(
        menu_title=None,
        options=[
            "Overview",
            "Content Trends",
            "Genre & Ratings",
            "Content Explorer"
        ],
        icons=[
            "house",
            "bar-chart-line",
            "layers",
            "search"
        ],
        default_index=0,
        orientation="vertical",
        styles={
            "container": {
                "padding": "0!important",
                "background-color": "#050505",
                "border": "none",
                "box-shadow": "none",
                "border-radius": "0!important"
            },
            "icon": {
                "color": "white",
                "font-size": "20px"
            },
            "nav-link": {
                "font-size": "16px",
                "text-align": "left",
                "margin": "4px 0px",
                "padding": "10px 12px",
                "border-radius": "8px",
                "color": "white"
            },
            "nav-link-selected": {
                "background": "linear-gradient(90deg, #E50914, #79070D)",
                "color": "white",
                "font-weight": "600"
            }
        }
    )


    st.markdown("---")

    st.markdown("### ⚲ Filters")

    content_type = st.selectbox(
        "Content Type",
        ["All", "Movie", "TV Show"]
    )

    country_list = (
        df["country"]
        .dropna()
        .str.split(", ")
        .explode()
        .str.strip()
        .unique()
    )

    country_list = sorted(
        country for country in country_list
        if country != "Not Available"
    )

    country = st.selectbox(
        "Country",
        ["All"] + country_list
    )

    min_year = int(df["release_year"].min())
    max_year = int(df["release_year"].max())

    year_range = st.slider(
        "Year Range",
        min_value=min_year,
        max_value=max_year,
        value=(min_year, max_year),
        key="year_range_filter"
    )

    
# Apply sidebar filters to the dataset
filtered_df = df.copy()

if content_type != "All":
    filtered_df = filtered_df[
        filtered_df["type"] == content_type
    ]

if country != "All":
    filtered_df = filtered_df[
        filtered_df["country"].str.contains(
            country,
            case=False,
            na=False,
            regex=False
        )
    ]

filtered_df = filtered_df[
    filtered_df["release_year"].between(
        year_range[0],
        year_range[1]
    )
]

# Calculate KPI values using filtered data
total_titles = len(filtered_df)

total_movies = len(filtered_df[filtered_df["type"] == "Movie"])

total_tv_shows = len(filtered_df[filtered_df["type"] == "TV Show"])

total_countries = (
    filtered_df["country"]
    .dropna()
    .str.split(", ")
    .explode()
    .str.strip()
    .replace("Not Available", pd.NA)
    .dropna()
    .nunique()
)

page_details = {
    "Overview": "A comprehensive view of Netflix's movies and TV shows catalog.",
    "Content Trends": "Analyze how Netflix's content library has evolved over time and across countries.",
    "Genre & Ratings": "Explore popular genres, content ratings, and movie and TV show durations.",
    "Content Explorer": "Search, filter and explore Netflix titles in the catalog."
}

st.markdown(
    f"""
    <div class="page-header">
        <div class="header-accent"></div>
        <div class="header-text">
            <h1>{selected_page}</h1>
            <p>{page_details[selected_page]}</p>
        </div>
        <div class="netflix-wordmark">
            <img src="data:image/png;base64,{netflix_wordmark_base64}">
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

if selected_page == "Overview":
    st.markdown(
    f"""
    <div style="display:grid; grid-template-columns:repeat(4, 1fr); gap:18px; margin-top:1px; margin-bottom:12px;">

    <div class="kpi-card">
    <div class="kpi-icon">
    <svg viewBox="0 0 64 64" width="58" height="58">
    <g fill="none" stroke="#E50914" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round">
    <rect x="9" y="22" width="47" height="34" rx="2"/>
    <path d="M7 22 L4 10 L51 3 L55 15 Z"/>
    <path d="M17 20 L13 8 M32 18 L28 6 M47 16 L43 4"/>
    </g>
    </svg>
    </div>
    <div>
    <div class="kpi-label">Total Titles</div>
    <div class="kpi-value">{total_titles:,}</div>
    </div>
    <div class="kpi-bottom-glow"></div>
    </div>

    <div class="kpi-card">
    <div class="kpi-icon">
    <svg viewBox="0 0 64 64" width="58" height="58">
    <g fill="none" stroke="#E50914" stroke-width="3.5" stroke-linejoin="round">
    <circle cx="29" cy="30" r="23"/>
    <circle cx="29" cy="30" r="8"/>
    <circle cx="29" cy="13" r="4"/>
    <circle cx="44" cy="30" r="4"/>
    <circle cx="29" cy="47" r="4"/>
    <circle cx="14" cy="30" r="4"/>
    <path d="M45 45 L57 57"/>
    <circle cx="52" cy="52" r="7"/>
    </g>
    </svg>
    </div>
    <div>
    <div class="kpi-label">Movies</div>
    <div class="kpi-value">{total_movies:,}</div>
    </div>
    <div class="kpi-bottom-glow"></div>
    </div>

    <div class="kpi-card">
    <div class="kpi-icon">
    <svg viewBox="0 0 64 64" width="58" height="58">
    <g fill="none" stroke="#E50914" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round">
    <rect x="7" y="15" width="50" height="36" rx="5"/>
    <path d="M22 7 L32 15 L42 7"/>
    <path d="M20 57 H44"/>
    </g>
    </svg>
    </div>
    <div>
    <div class="kpi-label">TV Shows</div>
    <div class="kpi-value">{total_tv_shows:,}</div>
    </div>
    <div class="kpi-bottom-glow"></div>
    </div>

    <div class="kpi-card">
    <div class="kpi-icon">
    <svg viewBox="0 0 64 64" width="58" height="58">
    <g fill="none" stroke="#E50914" stroke-width="3.5" stroke-linejoin="round">
    <circle cx="32" cy="32" r="27"/>
    <ellipse cx="32" cy="32" rx="12" ry="27"/>
    <path d="M6 32 H58 M12 18 H52 M12 46 H52"/>
    </g>
    </svg>
    </div>
    <div>
    <div class="kpi-label">Countries</div>
    <div class="kpi-value">{total_countries:,}</div>
    </div>
    <div class="kpi-bottom-glow"></div>
    </div>

    </div>
    """,
    unsafe_allow_html=True
    )

    # FIRST ROW: Movies vs TV Shows and Content Added Over the Years
    chart_col1, chart_col2 = st.columns([1, 1.55], gap="small")

    # CHART 1: Movies vs TV Shows
    with chart_col1:
        with st.container(border=True):
            st.markdown(
                "<h3 style='color:white; font-size:17px; margin:0 0 0 0;'>Movies vs TV Shows</h3>",
                unsafe_allow_html=True
            )

            content_counts = (
                filtered_df["type"]
                .value_counts()
                .reindex(["Movie", "TV Show"])
                .fillna(0)
            )

            fig, ax = plt.subplots(figsize=(4.2, 0.85))
            fig.subplots_adjust(left=0, right=1, top=1, bottom=0)

            if content_counts.sum() > 0:
                wedges, texts, autotexts = ax.pie(
                    content_counts,
                    labels=None,
                    autopct="%1.1f%%",
                    startangle=90,
                    colors=["#E50914", "#AAB2BD"],
                    wedgeprops={
                        "width": 0.35,
                        "edgecolor": "#111111"
                    },
                    pctdistance=0.82,
                    textprops={
                        "color": "white",
                        "fontsize": 4
                    },
                    radius=0.95,
                    center=(0.38, 0.5),
                )

                for percentage in autotexts:
                    percentage.set_color("white")
                    percentage.set_path_effects([
                        path_effects.withStroke(
                            linewidth=0.6,
                            foreground="black"
                        )
                    ])

                ax.text(
                    0.38, 0.5,
                    f"{content_counts.sum():,.0f}\nTitles",
                    ha="center",
                    va="center",
                    color="white",
                    fontsize=6,
                    fontweight="bold"
                )

                ax.legend(
                    wedges,
                    ["Movies", "TV Shows"],
                    loc="center left",
                    bbox_to_anchor=(0.98, 0.5),
                    frameon=False,
                    labelcolor="white",
                    fontsize=7
                )
            else:
                ax.text(
                    0.5, 0.5, "No data available",
                    ha="center", va="center",
                    color="white",
                    transform=ax.transAxes
                )
                    
            # Save the chart as a tightly cropped image
            chart_buffer = io.BytesIO()

            fig.savefig(
                chart_buffer,
                format="png",
                transparent=True,
                bbox_inches="tight",
                pad_inches=0.02,
                dpi=200
            )

            chart_buffer.seek(0)

            st.image(
                chart_buffer,
                use_container_width=True
            )

            plt.close(fig)


    # CHART 2: Content Added Over the Years
    with chart_col2:
        with st.container(border=True):
            st.markdown(
                "<h3 style='color:white; font-size:17px; margin:0 0 4px 0;'>Content Added Over the Years</h3>",
                unsafe_allow_html=True
            )

            # Convert date_added into datetime before extracting its year
            chart_data = filtered_df.copy()
            chart_data["date_added"] = pd.to_datetime(
                chart_data["date_added"],
                errors="coerce"
            )

            yearly_content = (
                chart_data.dropna(subset=["date_added"])
                .assign(year=lambda x: x["date_added"].dt.year)
                .groupby("year")
                .size()
                .reset_index(name="total")
            )

            fig, ax = plt.subplots(figsize=(7, 2.1))

            if not yearly_content.empty:
                ax.plot(
                    yearly_content["year"],
                    yearly_content["total"],
                    color="#E50914",
                    marker="o",
                    markersize=4,
                    linewidth=2
                )

                ax.fill_between(
                    yearly_content["year"],
                    yearly_content["total"],
                    color="#E50914",
                    alpha=0.20
                )

            ax.set_facecolor("#111111")
            fig.patch.set_facecolor("#111111")

            ax.tick_params(colors="white", labelsize=8)
            ax.set_xlabel("")
            ax.set_ylabel("")

            for spine in ax.spines.values():
                spine.set_color("#555555")

            ax.grid(axis="y", color="#444444", alpha=0.3)
            fig.tight_layout(pad=0.2)

            st.pyplot(fig, use_container_width=True)
            plt.close(fig)


    # SECOND ROW: Top 10 Content-Producing Countries
    chart_col3, chart_col4 = st.columns([1, 0.85], gap="small")

    # CHART 3: Top 10 Content-Producing Countries
    with chart_col3:
        with st.container(border=True):
            st.markdown(
                "<h3 style='color:white; font-size:17px; margin:0 0 4px 0;'>Top 10 Content-Producing Countries</h3>",
                unsafe_allow_html=True
            )

            country_data = (
                filtered_df["country"]
                .dropna()
                .str.split(",")
                .explode()
                .str.strip()
            )

            country_data = country_data[
                country_data != "Not Available"
            ]

            top_countries = country_data.value_counts().head(10)

            fig, ax = plt.subplots(figsize=(7, 2.5))

            if not top_countries.empty:
                bars = ax.barh(
                    top_countries.index[::-1],
                    top_countries.values[::-1],
                    color="#E50914",
                    height=0.65
                )

                ax.bar_label(
                    bars,
                    padding=4,
                    color="white",
                    fontsize=8
                )
            else:
                ax.text(
                    0.5, 0.5, "No data available",
                    ha="center", va="center",
                    color="white",
                    transform=ax.transAxes
                )

            ax.set_facecolor("#111111")
            fig.patch.set_facecolor("#111111")

            ax.tick_params(colors="white", labelsize=8)
            ax.set_xlabel("")
            ax.set_ylabel("")

            for spine in ax.spines.values():
                spine.set_visible(False)

            ax.grid(axis="x", color="#444444", alpha=0.3)
            ax.set_axisbelow(True)

            fig.tight_layout(pad=0.5)

            st.pyplot(fig, use_container_width=True)
            plt.close(fig)


    # CHART 4: Key Takeaways
    with chart_col4:
        with st.container(border=True, height=300):
            st.markdown(
                "<h3 style='color:white; font-size:17px; margin:0 0 12px 0;'>🎯 Key Takeaways</h3>",
                unsafe_allow_html=True
            )

            total_titles = len(filtered_df)

            movie_count = (filtered_df["type"] == "Movie").sum()
            tv_count = (filtered_df["type"] == "TV Show").sum()

            movie_percentage = (
                movie_count / total_titles * 100
                if total_titles > 0 else 0
            )

            tv_percentage = (
                tv_count / total_titles * 100
                if total_titles > 0 else 0
            )

            country_counts = (
                filtered_df["country"]
                .dropna()
                .str.split(",")
                .explode()
                .str.strip()
            )

            country_counts = country_counts[
                country_counts != "Not Available"
            ]

            top_country = (
                country_counts.value_counts().index[0]
                if not country_counts.empty else "Not Available"
            )

            takeaways = [
                f"Netflix has <b>{total_titles:,}</b> titles, including "
                f"<b>{movie_count:,}</b> movies ({movie_percentage:.1f}%) "
                f"and <b>{tv_count:,}</b> TV shows ({tv_percentage:.1f}%).",

                f"<b>{top_country}</b> is the leading content-producing "
                f"country in the current selection.",

                f"The current selection contains <b>{country_counts.nunique():,}</b> "
                f"distinct content-producing countries."
            ]

            for takeaway in takeaways:
                st.markdown(
                    f"""
    <div style="display:flex; align-items:flex-start; gap:12px; margin-bottom:18px;">
    <div style="background:#E50914; color:white; min-width:23px; height:23px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:13px; font-weight:bold;">✓</div>
    <div style="color:white; font-size:14px; line-height:1.5;">{takeaway}</div>
    </div>
                    """,
                    unsafe_allow_html=True
                )


if selected_page == "Content Trends":
        trends_df = filtered_df.copy()

        trends_df["date_added"] = pd.to_datetime(
            trends_df["date_added"],
            errors="coerce"
        )

        yearly_additions = (
            trends_df.dropna(subset=["date_added"])
            .groupby(trends_df["date_added"].dt.year)
            .size()
            .sort_index()
        )

        first_release_year = (
            int(yearly_additions.index.min())
            if not yearly_additions.empty else 0
        )

        latest_release_year = (
            int(yearly_additions.index.max())
            if not yearly_additions.empty else 0
        )

        total_growth = (
            (yearly_additions.iloc[-1] - yearly_additions.iloc[0])
            / yearly_additions.iloc[0] * 100
            if len(yearly_additions) > 1 and yearly_additions.iloc[0] > 0
            else 0
        )

        average_releases = (
            yearly_additions.mean()
            if not yearly_additions.empty else 0
        )

        
        st.markdown(
            f"""
            <div style="display:grid; grid-template-columns:repeat(4, 1fr); gap:18px; margin-top:1px; margin-bottom:12px;">

            <div class="kpi-card">
            <div class="kpi-icon">
            <svg viewBox="0 0 64 64" width="58" height="58">
            <g fill="none" stroke="#E50914" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">
            <rect x="7" y="10" width="50" height="46" rx="4"/>
            <path d="M7 23 H57 M19 5 V16 M45 5 V16"/>
            <path d="M19 34 H27 M37 34 H45 M19 44 H27"/>
            </g>
            </svg>
            </div>
            <div>
            <div class="kpi-label">First Addition Year</div>
            <div class="kpi-value">{first_release_year if first_release_year else "N/A"}</div>
            </div>
            <div class="kpi-bottom-glow"></div>
            </div>

            <div class="kpi-card">
            <div class="kpi-icon">
            <svg viewBox="0 0 64 64" width="58" height="58">
            <g fill="none" stroke="#E50914" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">
            <rect x="7" y="10" width="50" height="46" rx="4"/>
            <path d="M7 23 H57 M19 5 V16 M45 5 V16"/>
            <path d="M19 34 H27 M37 34 H45 M19 44 H27"/>
            <path d="M37 44 L42 49 L51 38"/>
            </g>
            </svg>
            </div>
            <div>
            <div class="kpi-label">Latest Addition Year</div>
            <div class="kpi-value">{latest_release_year if latest_release_year else "N/A"}</div>
            </div>
            <div class="kpi-bottom-glow"></div>
            </div>

            <div class="kpi-card">
            <div class="kpi-icon">
            <svg viewBox="0 0 64 64" width="58" height="58">
            <g fill="none" stroke="#E50914" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">
            <path d="M10 51 V13 M10 51 H56"/>
            <path d="M17 42 L29 31 L39 36 L53 16"/>
            <path d="M42 16 H53 V27"/>
            </g>
            </svg>
            </div>
            <div>
            <div class="kpi-label">Total Growth</div>
            <div class="kpi-value">{total_growth:,.1f}%</div>
            </div>
            <div class="kpi-bottom-glow"></div>
            </div>

            <div class="kpi-card">
            <div class="kpi-icon">
            <svg viewBox="0 0 64 64" width="58" height="58">
            <g fill="none" stroke="#E50914" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">
            <rect x="7" y="12" width="50" height="42" rx="4"/>
            <path d="M7 24 H57"/>
            <path d="M19 7 V17 M45 7 V17"/>
            <path d="M19 36 H25 M32 36 H38 M45 36 H51 M19 45 H25"/>
            </g>
            </svg>
            </div>
            <div>
            <div class="kpi-label">Avg. Releases / Year</div>
            <div class="kpi-value">{average_releases:,.0f}</div>
            </div>
            <div class="kpi-bottom-glow"></div>
            </div>

            </div>
                """,
                unsafe_allow_html=True
            )

        
        # FIRST ROW: Yearly Additions and Content Type Trends
        trend_col1, trend_col2 = st.columns([1, 1], gap="small")

        # CHART 1: Titles Added to Netflix Per Year
        with trend_col1:
            with st.container(border=True):
                st.markdown(
                    "<h3 style='color:white; font-size:17px; margin:0 0 4px 0;'>Titles Added to Netflix Per Year</h3>",
                    unsafe_allow_html=True
                )

                fig, ax = plt.subplots(figsize=(7, 2.2))

                if not yearly_additions.empty:

                    bars = ax.bar(
                        yearly_additions.index.astype(str),
                        yearly_additions.values,
                        color="#E50914",
                        width=0.65
                    )

                    ax.bar_label(
                        bars,
                        padding=3,
                        color="white",
                        fontsize=8
                    )

                else:
                    ax.text(
                        0.5, 0.5,
                        "No data available",
                        ha="center",
                        va="center",
                        color="white",
                        transform=ax.transAxes
                    )

                ax.set_facecolor("#111111")
                fig.patch.set_facecolor("#111111")

                ax.tick_params(axis="x", colors="white", labelsize=8)
                ax.tick_params(axis="y", colors="white", labelsize=8)

                ax.set_xlabel("")
                ax.set_ylabel("Number of Titles", color="white", fontsize=9)

                for spine in ax.spines.values():
                    spine.set_visible(False)

                ax.grid(axis="y", color="#444444", alpha=0.3)
                ax.set_axisbelow(True)

                fig.tight_layout(pad=0.4)

                st.pyplot(fig, use_container_width=True)
                plt.close(fig)

        
        # CHART 2: Movies vs TV Shows (Yearly Trend)
        with trend_col2:
            with st.container(border=True):

                st.markdown(
                    "<h3 style='color:white; font-size:17px; margin:0 0 4px 0;'>Movies vs TV Shows (Yearly Trend)</h3>",
                    unsafe_allow_html=True
                )

                trend_data = trends_df.dropna(subset=["date_added"]).copy()

                trend_data["year"] = trend_data["date_added"].dt.year

                yearly_type_trend = (
                    trend_data.groupby(["year", "type"])
                    .size()
                    .unstack(fill_value=0)
                )

                yearly_type_trend = yearly_type_trend.reindex(
                    columns=["Movie", "TV Show"],
                    fill_value=0
                )

                fig, ax = plt.subplots(figsize=(7, 2.2))

                if not yearly_type_trend.empty:

                    ax.plot(
                        yearly_type_trend.index,
                        yearly_type_trend["Movie"],
                        color="#E50914",
                        marker="o",
                        linewidth=2,
                        markersize=4,
                        label="Movies"
                    )

                    ax.fill_between(
                        yearly_type_trend.index,
                        yearly_type_trend["Movie"],
                        color="#E50914",
                        alpha=0.18
                    )

                    ax.plot(
                        yearly_type_trend.index,
                        yearly_type_trend["TV Show"],
                        color="#AAB2BD",
                        marker="o",
                        linewidth=2,
                        markersize=4,
                        label="TV Shows"
                    )

                    ax.fill_between(
                        yearly_type_trend.index,
                        yearly_type_trend["TV Show"],
                        color="#AAB2BD",
                        alpha=0.15
                    )

                    ax.legend(
                        facecolor="#111111",
                        edgecolor="none",
                        labelcolor="white",
                        fontsize=8
                    )

                else:
                    ax.text(
                        0.5, 0.5,
                        "No data available",
                        ha="center",
                        va="center",
                        color="white",
                        transform=ax.transAxes
                    )

                ax.set_facecolor("#111111")
                fig.patch.set_facecolor("#111111")

                ax.tick_params(colors="white", labelsize=8)
                ax.set_xlabel("")
                ax.set_ylabel("")

                for spine in ax.spines.values():
                    spine.set_color("#555555")

                ax.grid(axis="y", color="#444444", alpha=0.3)

                fig.tight_layout(pad=0.4)

                st.pyplot(fig, use_container_width=True)
                plt.close(fig)


        # SECOND ROW: Countries and Key Insights
        trend_col3, trend_col4 = st.columns([1, 1], gap="small")

        
        # CHART 3: Top 5 Countries - Yearly Growth
        with trend_col3:
            with st.container(border=True):

                st.markdown(
                    "<h3 style='color:white; font-size:17px; margin:0 0 4px 0;'>Top 5 Countries - Yearly Growth</h3>",
                    unsafe_allow_html=True
                )

                country_trend_data = trends_df.dropna(
                    subset=["date_added", "country"]
                ).copy()

                country_trend_data["year"] = (
                    country_trend_data["date_added"].dt.year
                )

                country_trend_data["country"] = (
                    country_trend_data["country"].str.split(",")
                )

                country_trend_data = country_trend_data.explode("country")

                country_trend_data["country"] = (
                    country_trend_data["country"].str.strip()
                )

                country_trend_data = country_trend_data[
                    country_trend_data["country"] != "Not Available"
                ]

                top_5_countries = (
                    country_trend_data["country"]
                    .value_counts()
                    .head(5)
                    .index
                )

                yearly_country_additions = (
                    country_trend_data[
                        country_trend_data["country"].isin(top_5_countries)
                    ]
                    .groupby(["year", "country"])
                    .size()
                    .unstack(fill_value=0)
                )

                fig, ax = plt.subplots(figsize=(7, 2.2))

                if not yearly_country_additions.empty:

                    for country in yearly_country_additions.columns:
                        ax.plot(
                            yearly_country_additions.index,
                            yearly_country_additions[country],
                            marker="o",
                            linewidth=1.8,
                            markersize=3,
                            label=country
                        )

                    ax.legend(
                        facecolor="#111111",
                        edgecolor="none",
                        labelcolor="white",
                        fontsize=7,
                        loc="upper left"
                    )

                else:
                    ax.text(
                        0.5, 0.5,
                        "No data available",
                        ha="center",
                        va="center",
                        color="white",
                        transform=ax.transAxes
                    )

                ax.set_facecolor("#111111")
                fig.patch.set_facecolor("#111111")

                ax.tick_params(colors="white", labelsize=7)
                ax.set_xlabel("")
                ax.set_ylabel("Titles Added", color="white", fontsize=8)

                for spine in ax.spines.values():
                    spine.set_color("#555555")

                ax.grid(axis="y", color="#444444", alpha=0.3)

                fig.tight_layout(pad=0.5)

                st.pyplot(fig, use_container_width=True)
                plt.close(fig)



        
        # CHART 4: Key Insights
        with trend_col4:
            with st.container(border=True, height=262):

                st.markdown(
                    "<h3 style='color:white; font-size:17px; margin:0 0 12px 0;'>🎯 Key Insights</h3>",
                    unsafe_allow_html=True
                )

                # Find the year with the highest content additions
                peak_year = (
                    int(yearly_additions.idxmax())
                    if not yearly_additions.empty else "N/A"
                )

                peak_count = (
                    int(yearly_additions.max())
                    if not yearly_additions.empty else 0
                )

                # Compare Movie and TV Show additions
                movie_additions = (
                    yearly_type_trend["Movie"].sum()
                    if not yearly_type_trend.empty else 0
                )

                tv_additions = (
                    yearly_type_trend["TV Show"].sum()
                    if not yearly_type_trend.empty else 0
                )

                dominant_type = (
                    "Movies" if movie_additions >= tv_additions
                    else "TV Shows"
                )
                
                movie_addition_percentage = (
                    movie_additions / (movie_additions + tv_additions) * 100
                    if (movie_additions + tv_additions) > 0 else 0
                )

                insights = [
                    f"The highest number of Netflix additions occurred in <b>{peak_year}</b>, with <b>{peak_count:,}</b> titles.",

                    f"<b>{dominant_type}</b> dominate Netflix additions, accounting for <b>{movie_addition_percentage:.1f}%</b> of selected titles.",

                    f"Netflix added an average of <b>{average_releases:,.0f}</b> titles per year during the selected period."
                ]

                for insight in insights:
                    st.markdown(
                        f"""
<div style="display:flex; align-items:flex-start; gap:12px; margin-bottom:18px;">
<div style="background:#E50914; color:white; min-width:23px; height:23px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:13px; font-weight:bold;">✓</div>
<div style="color:white; font-size:14px; line-height:1.5;">{insight}</div>
</div>
                        """,
                        unsafe_allow_html=True
                    )
