# Project 4: Personal Data Dashboard

Analyze productivity data and create beautiful visualizations with Python!

---

## What This Does

This is a **data science project** that:

1. **Generates sample data** - 30 days of productivity metrics
2. **Analyzes the data** - Statistical summaries and correlations
3. **Creates 6 different charts** - Line, bar, scatter, pie, histogram, area
4. **Saves everything** - CSV data + PNG dashboard

**You'll see how real data scientists work!**

---

## How to Run

```bash
cd 04-data-visualizer
./run.sh
```

**The script will:**
1. Generate 30 days of sample data
2. Analyze it (print statistics)
3. Create a beautiful dashboard with 6 charts
4. Save everything to files
5. Open the dashboard image automatically

---

## What You'll See

### 1. Data Analysis (in terminal)

```
DATA ANALYSIS SUMMARY
═══════════════════════════════════════

📊 Dataset Overview:
   Total days: 30
   Date range: 2025-12-09 to 2026-01-07

💼 Work Statistics:
   Average work hours: 7.8 hours/day
   Total work hours: 234.5 hours
   Most productive day: 2025-12-15 (9.8 hours)

🎯 Productivity Metrics:
   Average focus score: 8.2/10
   Total tasks completed: 245
   Average tasks/day: 8.2

😊 Wellbeing:
   Average mood: 7.1/10
   Exercise days: 12 (40%)

🔗 Interesting Correlations:
   Focus ↔ Mood: 0.76
   Exercise ↔ Mood: 0.42
   Work Hours ↔ Focus: 0.89
```

### 2. Visual Dashboard (6 charts)

**Chart 1: Work Hours Over Time** (Line chart)
- See your work hours trending over 30 days
- Spot patterns and outliers

**Chart 2: Tasks by Day of Week** (Bar chart)
- Which days are most productive?
- Weekend vs weekday comparison

**Chart 3: Focus vs Mood** (Scatter plot)
- How does focus relate to mood?
- Color-coded by exercise (green = exercised)

**Chart 4: Exercise Distribution** (Pie chart)
- What % of days did you exercise?

**Chart 5: Mood Distribution** (Histogram)
- How often are you in a good mood?
- See the distribution

**Chart 6: Productivity Trends** (Stacked area)
- All metrics on one chart
- Normalized for comparison

---

## What You'll Learn

### Data Science Concepts

**1. Pandas DataFrames**
```python
import pandas as pd

# Create a DataFrame (like Excel in Python)
df = pd.DataFrame(data)

# Basic operations
df.head()              # First 5 rows
df.describe()          # Statistics
df['column'].mean()    # Average
df.groupby('day')      # Group by day
```

**2. Data Analysis**
```python
# Statistical measures
mean = df['work_hours'].mean()
total = df['tasks'].sum()
max_day = df.loc[df['work_hours'].idxmax()]

# Correlations
correlation = df['focus'].corr(df['mood'])
```

**3. Data Visualization with Matplotlib**
```python
import matplotlib.pyplot as plt

# Line chart
plt.plot(x, y, marker='o')

# Bar chart
plt.bar(categories, values, color='blue')

# Scatter plot
plt.scatter(x, y, c=colors, s=100)

# Pie chart
plt.pie(values, labels=labels, autopct='%1.1f%%')

# Save figure
plt.savefig('chart.png', dpi=300)
```

**4. Working with CSV Files**
```python
# Write to CSV
df.to_csv('data.csv', index=False)

# Read from CSV
df = pd.read_csv('data.csv')
```

**5. Date/Time Manipulation**
```python
from datetime import datetime, timedelta

# Parse dates
df['date_dt'] = pd.to_datetime(df['date'])

# Day of week
df['day'] = df['date_dt'].strftime('%A')
```

---

## Files Generated

```
04-data-visualizer/
├── productivity_data.csv        ← Your data (edit this!)
├── productivity_dashboard.png   ← Visual dashboard
├── analyze.py                   ← Main script
├── run.sh                       ← Run script
└── README.md                    ← You are here
```

---

## Customization Ideas

### Easy Changes

1. **Use Your Own Data**
   - Edit `productivity_data.csv`
   - Add your actual work hours, mood, etc.
   - Run script again to see YOUR data visualized!

2. **Change Colors**
   ```python
   colors = ['#3498db', '#e74c3c', '#2ecc71']  # Blue, red, green
   ```

3. **Add More Metrics**
   - Sleep hours
   - Coffee cups
   - Screen time
   - Anything you track!

### Medium Challenges

4. **Different Chart Types**
   - Box plots for outliers
   - Heatmaps for correlations
   - Violin plots for distributions

5. **Time Series Analysis**
   - Moving averages (7-day trend)
   - Week-over-week comparisons
   - Predict future productivity

6. **Export to HTML**
   - Create an interactive HTML dashboard
   - Use plotly for interactive charts

### Advanced Features

7. **Real Data Sources**
   - Import from Google Sheets
   - Connect to fitness tracker APIs
   - Parse Apple Health data

8. **Machine Learning**
   - Predict tomorrow's mood based on today's data
   - Cluster similar days together
   - Anomaly detection

---

## Example Output

**Terminal:**
```
Generating sample data for last 30 days...
✅ Sample data saved to productivity_data.csv

📋 Sample of the data:
        date day_of_week  work_hours  focus_score  tasks  mood  exercise
  2025-12-09      Monday         8.2          8.5    12   7.2      True
  2025-12-10     Tuesday         7.8          7.9    10   6.8     False
  ...

Creating visualizations...
✅ Dashboard saved to productivity_dashboard.png

✅ ANALYSIS COMPLETE!
```

**Dashboard image opens automatically!**

---

## Data Science Workflow

This project follows the standard data science workflow:

```
1. Data Collection
   ↓ (generate_sample_data)

2. Data Cleaning
   ↓ (pandas operations)

3. Exploratory Analysis
   ↓ (analyze_data)

4. Visualization
   ↓ (create_visualizations)

5. Insights & Reporting
   ↓ (saved charts + CSV)
```

---

## Python Libraries Used

| Library | Purpose | Install |
|---------|---------|---------|
| **pandas** | Data manipulation | `pip install pandas` |
| **matplotlib** | Visualization | `pip install matplotlib` |
| **numpy** | Numerical operations | `pip install numpy` |

All installed automatically by `run.sh`!

---

## Troubleshooting

**Charts not showing?**
- They auto-save to `productivity_dashboard.png`
- Open the file manually if window doesn't appear

**Want different date range?**
- Edit line 33: `for i in range(30)` → `range(90)` for 90 days

**CSV file doesn't open?**
- Use Excel, Google Sheets, or any text editor
- Format: comma-separated values

**Matplotlib errors?**
- Make sure venv is activated: `source venv/bin/activate`
- Reinstall: `pip install --upgrade matplotlib`

---

## Real-World Applications

This same pattern is used for:

- **Business Analytics** - Sales data, customer trends
- **Health Tracking** - Fitness metrics, sleep patterns
- **Finance** - Stock analysis, portfolio performance
- **Science** - Experiment results, research data
- **Social Media** - Engagement metrics, growth tracking

**You're learning industry-standard tools!**

---

## Next Steps

1. **Run it** - See the sample data dashboard
2. **Edit the CSV** - Add your own data
3. **Customize charts** - Change colors, titles
4. **Add new metrics** - Track whatever you want!
5. **Share your dashboard** - Export and share the PNG

---

## Resources

**Libraries:**
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Matplotlib Gallery](https://matplotlib.org/stable/gallery/index.html)
- [Seaborn](https://seaborn.pydata.org/) - Even prettier charts

**Learning:**
- [Kaggle Learn](https://www.kaggle.com/learn) - Free data science courses
- [Python Data Science Handbook](https://jakevdp.github.io/PythonDataScienceHandbook/)

**Datasets:**
- [Kaggle Datasets](https://www.kaggle.com/datasets)
- [Google Dataset Search](https://datasetsearch.research.google.com/)
- [UCI ML Repository](https://archive.ics.uci.edu/ml/index.php)

---

**This is what data scientists do every day!** 📊

Start with the sample data, then add your own. Make it yours! 🚀
