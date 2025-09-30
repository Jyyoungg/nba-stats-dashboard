# 🏀 NBA Player Statistics Dashboard

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-1.28+-red.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

An interactive data visualization dashboard for analyzing NBA player statistics from the 2023-2024 season. Built with Streamlit, Plotly, and Pandas to showcase data analysis and visualization skills.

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

## 🎓 Skills Demonstrated

This project showcases:
- **Data Analysis** - Statistical analysis and insights extraction
- **Data Visualization** - Creating meaningful, interactive charts
- **Python Programming** - Pandas, Plotly, Streamlit
- **UI/UX Design** - User-friendly dashboard interface
- **Data Storytelling** - Presenting insights clearly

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
- **Data Visualization Portfolio** - Demonstrate data analysis skills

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
- Portfolio: Data Analyst

## 🙏 Acknowledgments

- NBA statistics data for the 2023-2024 season
- Built as a data analyst portfolio project
- Streamlit for the amazing framework

---

⭐ If you find this project useful, please consider giving it a star!