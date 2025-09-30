# 🏀 NBA Player Statistics Dashboard

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-1.28+-red.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

As a lifelong NBA fan, I built this interactive dashboard to analyze player statistics from the 2023-2024 season. This project allows users to explore performance metrics, compare their favorite players, and uncover insights through dynamic visualizations.

Built with Streamlit, Plotly, and Pandas.

## 📊 Features

- **Interactive Filtering** - Filter by team, position, and statistical ranges
- **Dynamic Visualizations** - 10+ charts including bar charts, scatter plots, pie charts, and radar charts
- **Player Comparison Tool** - Side-by-side comparison of any two players with radar chart visualization
- **Real-time Data Analysis** - Instantly update visualizations based on user selections
- **Data Export** - Download filtered datasets as CSV
- **Responsive Design** - Clean, modern UI that works on all screen sizes

## 🎯 Dashboard Sections

### 1. Overview Tab
- Top 10 scorers visualization
- Points distribution histogram
- Position distribution pie chart
- Key metrics summary cards

### 2. Performance Analysis Tab
- Scoring efficiency analysis (PPG vs FG%)
- Rebounds vs Assists correlation
- Age vs Performance insights
- Multi-dimensional scatter plots

### 3. Player Comparison Tab
- Side-by-side player statistics
- Delta metrics showing differences
- Interactive radar chart comparison
- Custom player selection

### 4. Data Table Tab
- Searchable player database
- Sortable columns
- Highlighted top performers
- CSV export functionality

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup

1. Clone the repository:
```bash
git clone https://github.com/Jyyoungg/nba-stats-dashboard.git
cd nba-stats-dashboard
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the dashboard:
```bash
streamlit run app.py
```

4. Open your browser to `http://localhost:8501`

## 📦 Dependencies

- **streamlit** - Web application framework
- **pandas** - Data manipulation and analysis
- **plotly** - Interactive visualizations
- **numpy** - Numerical computing

## 🎨 Screenshots

### Main Dashboard
The dashboard features a clean, modern interface with interactive filters and real-time data updates.

### Player Comparison
Compare any two players side-by-side with visual metrics and radar charts.

## 📈 Data Insights

The dashboard analyzes 30+ top NBA players across multiple dimensions:
- **Scoring Metrics**: PPG, FG%, Minutes Played
- **Playmaking**: Assists Per Game
- **Rebounding**: Rebounds Per Game
- **Demographics**: Age, Position, Team

## 🛠️ Technical Implementation

### Data Processing
```python
- Pandas DataFrames for efficient data manipulation
- Cached data loading for optimal performance
- Dynamic filtering with multiple parameters
```

### Visualizations
```python
- Plotly Express for quick, interactive charts
- Plotly Graph Objects for custom radar charts
- Color-coded metrics for easy interpretation
```

### User Interface
```python
- Streamlit components for interactive widgets
- Multi-column layouts for responsive design
- Custom CSS for enhanced styling
```

## 📊 Key Metrics Tracked

| Metric | Description |
|--------|-------------|
| PPG | Points Per Game |
| RPG | Rebounds Per Game |
| APG | Assists Per Game |
| FG% | Field Goal Percentage |
| MPG | Minutes Per Game |

## 🎓 What I Learned

Building this project helped me develop:
- **Data Analysis** - Working with statistical datasets and extracting insights
- **Data Visualization** - Creating interactive, meaningful charts
- **Python Programming** - Hands-on experience with Pandas, Plotly, and Streamlit
- **UI/UX Design** - Building an intuitive, user-friendly interface
- **Problem Solving** - Implementing complex features like player comparisons and dynamic filtering

## 🔮 Future Enhancements

- [ ] Add team-level statistics and comparisons
- [ ] Integrate live NBA API for real-time data
- [ ] Add historical season comparisons
- [ ] Implement advanced analytics (PER, Win Shares, etc.)
- [ ] Add predictive modeling for player performance
- [ ] Create custom color themes

## 🌐 Deployment

This dashboard can be deployed for free on:
- **Streamlit Cloud** - One-click deployment
- **Heroku** - Container-based deployment
- **AWS/GCP** - Cloud platform deployment

### Deploy to Streamlit Cloud
1. Push code to GitHub
2. Visit [share.streamlit.io](https://share.streamlit.io)
3. Connect your repository
4. Deploy!

## 📝 Use Cases

- **Player Scouting** - Compare and evaluate player performance
- **Fantasy Basketball** - Analyze player statistics for draft decisions
- **Sports Analytics** - Study correlations between different metrics
- **NBA Fans** - Explore and visualize your favorite players' stats

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## 📄 License

This project is licensed under the MIT License.

## 👤 Author

**Jyyoungg**
- GitHub: [@Jyyoungg](https://github.com/Jyyoungg)

## 🙏 Acknowledgments

- NBA statistics data for the 2023-2024 season
- Streamlit for the amazing framework
- The NBA community for inspiring this project

---

⭐ If you find this project useful, please consider giving it a star!