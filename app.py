import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="NBA Stats Dashboard",
    page_icon="🏀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        padding: 0rem 1rem;
    }
    .stMetric {
        background-color: #f0f2f6;
        padding: 15px;
        border-radius: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

# Sample NBA data (2023-2024 season stats - Top 30 players)
@st.cache_data
def load_data():
    data = {
        'Player': ['Luka Doncic', 'Shai Gilgeous-Alexander', 'Giannis Antetokounmpo',
                   'Joel Embiid', 'Nikola Jokic', 'Jayson Tatum', 'Kevin Durant',
                   'LeBron James', 'Stephen Curry', 'Damian Lillard', 'Anthony Edwards',
                   'Devin Booker', 'Donovan Mitchell', 'Tyrese Maxey', 'Kawhi Leonard',
                   'Ja Morant', 'Trae Young', 'De\'Aaron Fox', 'Paolo Banchero',
                   'Scottie Barnes', 'Franz Wagner', 'Alperen Sengun', 'Tyrese Haliburton',
                   'Jalen Brunson', 'Anthony Davis', 'Jimmy Butler', 'Bam Adebayo',
                   'Julius Randle', 'DeMar DeRozan', 'Zion Williamson'],
        'Team': ['DAL', 'OKC', 'MIL', 'PHI', 'DEN', 'BOS', 'PHX', 'LAL', 'GSW', 'MIL',
                 'MIN', 'PHX', 'CLE', 'PHI', 'LAC', 'MEM', 'ATL', 'SAC', 'ORL', 'TOR',
                 'ORL', 'HOU', 'IND', 'NYK', 'LAL', 'MIA', 'MIA', 'NYK', 'CHI', 'NOP'],
        'Position': ['PG', 'SG', 'PF', 'C', 'C', 'SF', 'SF', 'SF', 'PG', 'PG',
                     'SG', 'SG', 'SG', 'PG', 'SF', 'PG', 'PG', 'PG', 'SF', 'SF',
                     'SF', 'C', 'PG', 'PG', 'PF', 'SF', 'C', 'PF', 'SF', 'PF'],
        'PPG': [33.9, 30.1, 30.4, 34.7, 26.4, 26.9, 27.1, 25.7, 26.4, 24.3,
                25.9, 27.1, 27.1, 25.9, 23.7, 25.1, 25.7, 26.6, 20.0, 19.9,
                19.7, 21.1, 20.1, 28.7, 24.7, 20.8, 19.3, 24.0, 24.0, 22.9],
        'RPG': [9.2, 5.5, 11.5, 11.0, 12.4, 8.1, 6.6, 7.3, 4.5, 4.4,
                5.4, 4.5, 5.1, 3.7, 6.1, 5.6, 2.8, 4.6, 6.9, 7.8,
                5.3, 9.3, 3.9, 3.6, 12.6, 5.3, 10.4, 9.2, 4.3, 5.7],
        'APG': [9.8, 6.2, 6.5, 5.6, 9.0, 4.9, 5.0, 8.3, 5.1, 7.0,
                5.1, 6.1, 6.1, 6.2, 2.9, 8.1, 10.8, 5.6, 3.9, 6.1,
                3.7, 5.0, 10.9, 6.7, 3.5, 5.0, 3.9, 5.0, 5.3, 5.1],
        'FG_Percent': [48.7, 53.5, 61.1, 52.9, 58.3, 47.1, 52.3, 54.0, 45.0, 42.4,
                       46.1, 49.2, 46.2, 45.0, 52.5, 47.1, 42.9, 46.5, 45.5, 46.7,
                       48.2, 53.7, 47.7, 47.9, 55.6, 49.9, 54.8, 47.2, 48.0, 57.0],
        'Minutes': [37.5, 34.2, 35.2, 34.6, 34.6, 35.9, 37.2, 35.3, 32.7, 35.3,
                    35.9, 36.4, 35.5, 37.0, 33.9, 29.8, 34.8, 35.8, 33.9, 34.8,
                    32.9, 32.6, 32.6, 35.4, 34.0, 33.8, 33.7, 35.8, 37.8, 31.6],
        'Age': [24, 25, 29, 29, 28, 25, 35, 39, 35, 33, 22, 27, 27, 23, 32,
                24, 25, 26, 21, 22, 22, 21, 23, 27, 30, 34, 26, 29, 34, 23]
    }
    return pd.DataFrame(data)

# Load data
df = load_data()

# Title and description
st.title("🏀 NBA Player Statistics Dashboard")
st.markdown("### Interactive analysis of NBA player performance metrics for the 2023-2024 season")
st.markdown("---")

# Sidebar filters
st.sidebar.header("🔍 Filters")

# Team filter
teams = ['All Teams'] + sorted(df['Team'].unique().tolist())
selected_team = st.sidebar.selectbox("Select Team", teams)

# Position filter
positions = ['All Positions'] + sorted(df['Position'].unique().tolist())
selected_position = st.sidebar.selectbox("Select Position", positions)

# Stats range filters
st.sidebar.subheader("Statistics Range")
ppg_range = st.sidebar.slider("Points Per Game (PPG)",
                               float(df['PPG'].min()),
                               float(df['PPG'].max()),
                               (float(df['PPG'].min()), float(df['PPG'].max())))

# Apply filters
filtered_df = df.copy()
if selected_team != 'All Teams':
    filtered_df = filtered_df[filtered_df['Team'] == selected_team]
if selected_position != 'All Positions':
    filtered_df = filtered_df[filtered_df['Position'] == selected_position]
filtered_df = filtered_df[(filtered_df['PPG'] >= ppg_range[0]) & (filtered_df['PPG'] <= ppg_range[1])]

# Key Metrics
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Players", len(filtered_df))
with col2:
    st.metric("Avg PPG", f"{filtered_df['PPG'].mean():.1f}")
with col3:
    st.metric("Avg RPG", f"{filtered_df['RPG'].mean():.1f}")
with col4:
    st.metric("Avg APG", f"{filtered_df['APG'].mean():.1f}")

st.markdown("---")

# Main content tabs
tab1, tab2, tab3, tab4 = st.tabs(["📊 Overview", "🎯 Performance Analysis", "📈 Comparisons", "📋 Data Table"])

with tab1:
    st.subheader("Top Scorers")

    # Top 10 scorers bar chart
    top_scorers = filtered_df.nlargest(10, 'PPG')
    fig_scorers = px.bar(top_scorers,
                         x='Player',
                         y='PPG',
                         color='PPG',
                         color_continuous_scale='Blues',
                         title='Top 10 Players by Points Per Game',
                         labels={'PPG': 'Points Per Game'})
    fig_scorers.update_layout(showlegend=False, height=400)
    st.plotly_chart(fig_scorers, use_container_width=True)

    col1, col2 = st.columns(2)

    with col1:
        # Points distribution
        fig_dist = px.histogram(filtered_df,
                               x='PPG',
                               nbins=15,
                               title='Points Per Game Distribution',
                               labels={'PPG': 'Points Per Game', 'count': 'Number of Players'},
                               color_discrete_sequence=['#1f77b4'])
        fig_dist.update_layout(height=350)
        st.plotly_chart(fig_dist, use_container_width=True)

    with col2:
        # Position distribution
        position_counts = filtered_df['Position'].value_counts()
        fig_position = px.pie(values=position_counts.values,
                             names=position_counts.index,
                             title='Players by Position',
                             hole=0.4)
        fig_position.update_layout(height=350)
        st.plotly_chart(fig_position, use_container_width=True)

with tab2:
    st.subheader("Performance Metrics Analysis")

    # Scatter plot: PPG vs Field Goal Percentage
    fig_scatter = px.scatter(filtered_df,
                            x='FG_Percent',
                            y='PPG',
                            size='Minutes',
                            color='Position',
                            hover_data=['Player', 'Team'],
                            title='Scoring Efficiency: PPG vs Field Goal %',
                            labels={'FG_Percent': 'Field Goal %', 'PPG': 'Points Per Game'})
    fig_scatter.update_layout(height=400)
    st.plotly_chart(fig_scatter, use_container_width=True)

    col1, col2 = st.columns(2)

    with col1:
        # Rebounds vs Assists
        fig_reb_ast = px.scatter(filtered_df,
                                x='RPG',
                                y='APG',
                                color='Position',
                                size='PPG',
                                hover_data=['Player', 'Team'],
                                title='Rebounds vs Assists',
                                labels={'RPG': 'Rebounds Per Game', 'APG': 'Assists Per Game'})
        fig_reb_ast.update_layout(height=400)
        st.plotly_chart(fig_reb_ast, use_container_width=True)

    with col2:
        # Age vs PPG
        fig_age = px.scatter(filtered_df,
                           x='Age',
                           y='PPG',
                           color='Position',
                           size='Minutes',
                           hover_data=['Player', 'Team'],
                           title='Age vs Scoring Performance',
                           labels={'Age': 'Player Age', 'PPG': 'Points Per Game'})
        fig_age.update_layout(height=400)
        st.plotly_chart(fig_age, use_container_width=True)

with tab3:
    st.subheader("Player Comparison Tool")

    col1, col2 = st.columns(2)

    with col1:
        player1 = st.selectbox("Select Player 1", filtered_df['Player'].tolist(), key='p1')
    with col2:
        player2 = st.selectbox("Select Player 2",
                              [p for p in filtered_df['Player'].tolist() if p != player1],
                              key='p2')

    if player1 and player2:
        p1_data = filtered_df[filtered_df['Player'] == player1].iloc[0]
        p2_data = filtered_df[filtered_df['Player'] == player2].iloc[0]

        # Comparison metrics
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown(f"**{player1}**")
            st.metric("PPG", f"{p1_data['PPG']:.1f}")
            st.metric("RPG", f"{p1_data['RPG']:.1f}")
            st.metric("APG", f"{p1_data['APG']:.1f}")
            st.metric("FG%", f"{p1_data['FG_Percent']:.1f}%")

        with col2:
            st.markdown("**Difference**")
            st.metric("PPG Diff", f"{p1_data['PPG'] - p2_data['PPG']:.1f}",
                     delta=f"{p1_data['PPG'] - p2_data['PPG']:.1f}")
            st.metric("RPG Diff", f"{p1_data['RPG'] - p2_data['RPG']:.1f}",
                     delta=f"{p1_data['RPG'] - p2_data['RPG']:.1f}")
            st.metric("APG Diff", f"{p1_data['APG'] - p2_data['APG']:.1f}",
                     delta=f"{p1_data['APG'] - p2_data['APG']:.1f}")
            st.metric("FG% Diff", f"{p1_data['FG_Percent'] - p2_data['FG_Percent']:.1f}%",
                     delta=f"{p1_data['FG_Percent'] - p2_data['FG_Percent']:.1f}%")

        with col3:
            st.markdown(f"**{player2}**")
            st.metric("PPG", f"{p2_data['PPG']:.1f}")
            st.metric("RPG", f"{p2_data['RPG']:.1f}")
            st.metric("APG", f"{p2_data['APG']:.1f}")
            st.metric("FG%", f"{p2_data['FG_Percent']:.1f}%")

        # Radar chart comparison
        categories = ['PPG', 'RPG', 'APG', 'FG_Percent', 'Minutes']

        fig_radar = go.Figure()

        fig_radar.add_trace(go.Scatterpolar(
            r=[p1_data[cat] for cat in categories],
            theta=categories,
            fill='toself',
            name=player1
        ))

        fig_radar.add_trace(go.Scatterpolar(
            r=[p2_data[cat] for cat in categories],
            theta=categories,
            fill='toself',
            name=player2
        ))

        fig_radar.update_layout(
            polar=dict(radialaxis=dict(visible=True)),
            showlegend=True,
            title="Player Stats Comparison (Radar Chart)",
            height=500
        )

        st.plotly_chart(fig_radar, use_container_width=True)

with tab4:
    st.subheader("Full Player Statistics")

    # Search functionality
    search = st.text_input("🔍 Search for a player", "")
    if search:
        display_df = filtered_df[filtered_df['Player'].str.contains(search, case=False)]
    else:
        display_df = filtered_df

    # Sort options
    sort_col = st.selectbox("Sort by", ['PPG', 'RPG', 'APG', 'FG_Percent', 'Minutes', 'Age'])
    sort_order = st.radio("Order", ['Descending', 'Ascending'], horizontal=True)

    display_df = display_df.sort_values(by=sort_col, ascending=(sort_order == 'Ascending'))

    # Display dataframe
    st.dataframe(display_df.style.highlight_max(axis=0,
                                                subset=['PPG', 'RPG', 'APG', 'FG_Percent'],
                                                color='lightgreen'),
                use_container_width=True,
                height=400)

    # Download button
    csv = display_df.to_csv(index=False)
    st.download_button(
        label="📥 Download Data as CSV",
        data=csv,
        file_name=f"nba_stats_{datetime.now().strftime('%Y%m%d')}.csv",
        mime="text/csv"
    )

# Footer
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: gray;'>
        <p>NBA Statistics Dashboard | Data Analyst Portfolio Project</p>
        <p>Built with Streamlit, Plotly, and Pandas</p>
    </div>
    """, unsafe_allow_html=True)