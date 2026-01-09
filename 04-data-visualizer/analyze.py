#!/usr/bin/env python3
"""
PROJECT 4: Personal Data Dashboard
Analyze sample productivity data and create beautiful visualizations

WHAT YOU'LL LEARN:
- Pandas for data manipulation
- Matplotlib for data visualization
- Working with CSV files
- Statistical analysis
- Creating charts (line, bar, scatter, pie)
- Data aggregation and grouping
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime, timedelta
import random

# Set style for better-looking plots
plt.style.use('seaborn-v0_8-darkgrid')

# =============================================================================
# GENERATE SAMPLE DATA (You can replace this with real data later!)
# =============================================================================

def generate_sample_data():
    """
    Generate 30 days of sample productivity data

    This simulates:
    - Work hours per day
    - Focus score (1-10)
    - Tasks completed
    - Mood (1-10)
    - Exercise (yes/no)
    """

    print("Generating sample data for last 30 days...")

    # Start from 30 days ago
    start_date = datetime.now() - timedelta(days=30)

    data = []

    for i in range(30):
        date = start_date + timedelta(days=i)

        # Simulate realistic patterns
        is_weekend = date.weekday() >= 5  # Saturday=5, Sunday=6

        # Less work on weekends
        work_hours = random.uniform(2, 5) if is_weekend else random.uniform(6, 10)

        # Focus correlates with work hours
        focus_score = min(10, work_hours + random.uniform(-2, 2))

        # Tasks completed roughly proportional to focus
        tasks_completed = int(focus_score * random.uniform(0.8, 1.5))

        # Mood is higher on weekends and when productive
        mood_base = 7 if is_weekend else 6
        mood = min(10, mood_base + random.uniform(-2, 3))

        # More likely to exercise on weekends
        exercise = random.choice([True, False]) if is_weekend else random.random() > 0.6

        data.append({
            'date': date.strftime('%Y-%m-%d'),
            'day_of_week': date.strftime('%A'),
            'work_hours': round(work_hours, 1),
            'focus_score': round(focus_score, 1),
            'tasks_completed': tasks_completed,
            'mood': round(mood, 1),
            'exercise': exercise
        })

    # Convert to DataFrame
    df = pd.DataFrame(data)

    # Save to CSV
    df.to_csv('productivity_data.csv', index=False)
    print("✅ Sample data saved to productivity_data.csv\n")

    return df

# =============================================================================
# DATA ANALYSIS FUNCTIONS
# =============================================================================

def analyze_data(df):
    """
    Perform basic statistical analysis
    """

    print("=" * 60)
    print("DATA ANALYSIS SUMMARY")
    print("=" * 60)

    print(f"\n📊 Dataset Overview:")
    print(f"   Total days: {len(df)}")
    print(f"   Date range: {df['date'].min()} to {df['date'].max()}")

    print(f"\n💼 Work Statistics:")
    print(f"   Average work hours: {df['work_hours'].mean():.1f} hours/day")
    print(f"   Total work hours: {df['work_hours'].sum():.1f} hours")
    print(f"   Most productive day: {df.loc[df['work_hours'].idxmax(), 'date']} ({df['work_hours'].max():.1f} hours)")

    print(f"\n🎯 Productivity Metrics:")
    print(f"   Average focus score: {df['focus_score'].mean():.1f}/10")
    print(f"   Total tasks completed: {df['tasks_completed'].sum()}")
    print(f"   Average tasks/day: {df['tasks_completed'].mean():.1f}")

    print(f"\n😊 Wellbeing:")
    print(f"   Average mood: {df['mood'].mean():.1f}/10")
    print(f"   Exercise days: {df['exercise'].sum()} ({df['exercise'].sum()/len(df)*100:.0f}%)")

    # Correlation analysis
    print(f"\n🔗 Interesting Correlations:")

    # Convert boolean to int for correlation
    df_numeric = df.copy()
    df_numeric['exercise'] = df_numeric['exercise'].astype(int)

    corr_focus_mood = df_numeric['focus_score'].corr(df_numeric['mood'])
    corr_exercise_mood = df_numeric['exercise'].corr(df_numeric['mood'])
    corr_work_focus = df_numeric['work_hours'].corr(df_numeric['focus_score'])

    print(f"   Focus ↔ Mood: {corr_focus_mood:.2f}")
    print(f"   Exercise ↔ Mood: {corr_exercise_mood:.2f}")
    print(f"   Work Hours ↔ Focus: {corr_work_focus:.2f}")

    print("\n" + "=" * 60 + "\n")

# =============================================================================
# VISUALIZATION FUNCTIONS
# =============================================================================

def create_visualizations(df):
    """
    Create multiple types of charts
    """

    print("Creating visualizations...")

    # Create a figure with multiple subplots
    fig = plt.figure(figsize=(16, 12))

    # Convert date to datetime for better plotting
    df['date_dt'] = pd.to_datetime(df['date'])

    # -------------------------------------------------------------------------
    # 1. LINE CHART: Work Hours Over Time
    # -------------------------------------------------------------------------
    ax1 = plt.subplot(3, 2, 1)
    ax1.plot(df['date_dt'], df['work_hours'], marker='o', linewidth=2, markersize=6)
    ax1.set_title('Work Hours Over Time', fontsize=14, fontweight='bold')
    ax1.set_xlabel('Date')
    ax1.set_ylabel('Hours')
    ax1.grid(True, alpha=0.3)
    plt.xticks(rotation=45)

    # -------------------------------------------------------------------------
    # 2. BAR CHART: Average Productivity by Day of Week
    # -------------------------------------------------------------------------
    ax2 = plt.subplot(3, 2, 2)

    # Group by day of week
    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    df['day_of_week'] = pd.Categorical(df['day_of_week'], categories=day_order, ordered=True)
    day_stats = df.groupby('day_of_week')['tasks_completed'].mean().reindex(day_order)

    colors = ['#3498db' if day in ['Saturday', 'Sunday'] else '#2ecc71' for day in day_order]
    ax2.bar(range(len(day_stats)), day_stats.values, color=colors)
    ax2.set_title('Average Tasks Completed by Day', fontsize=14, fontweight='bold')
    ax2.set_xlabel('Day of Week')
    ax2.set_ylabel('Tasks')
    ax2.set_xticks(range(len(day_order)))
    ax2.set_xticklabels([day[:3] for day in day_order])
    ax2.grid(True, alpha=0.3, axis='y')

    # -------------------------------------------------------------------------
    # 3. SCATTER PLOT: Focus vs Mood
    # -------------------------------------------------------------------------
    ax3 = plt.subplot(3, 2, 3)

    # Color by exercise
    colors = ['#e74c3c' if not ex else '#27ae60' for ex in df['exercise']]
    ax3.scatter(df['focus_score'], df['mood'], c=colors, alpha=0.6, s=100)
    ax3.set_title('Focus Score vs Mood', fontsize=14, fontweight='bold')
    ax3.set_xlabel('Focus Score')
    ax3.set_ylabel('Mood')
    ax3.grid(True, alpha=0.3)

    # Add legend
    from matplotlib.patches import Patch
    legend_elements = [
        Patch(facecolor='#27ae60', label='With Exercise'),
        Patch(facecolor='#e74c3c', label='No Exercise')
    ]
    ax3.legend(handles=legend_elements, loc='lower right')

    # -------------------------------------------------------------------------
    # 4. PIE CHART: Exercise Distribution
    # -------------------------------------------------------------------------
    ax4 = plt.subplot(3, 2, 4)

    exercise_counts = df['exercise'].value_counts()
    labels = ['Exercise Days', 'No Exercise']
    colors_pie = ['#27ae60', '#e74c3c']

    ax4.pie(exercise_counts.values, labels=labels, autopct='%1.1f%%',
            colors=colors_pie, startangle=90)
    ax4.set_title('Exercise Distribution', fontsize=14, fontweight='bold')

    # -------------------------------------------------------------------------
    # 5. HISTOGRAM: Mood Distribution
    # -------------------------------------------------------------------------
    ax5 = plt.subplot(3, 2, 5)

    ax5.hist(df['mood'], bins=10, color='#9b59b6', alpha=0.7, edgecolor='black')
    ax5.set_title('Mood Distribution', fontsize=14, fontweight='bold')
    ax5.set_xlabel('Mood Score')
    ax5.set_ylabel('Frequency')
    ax5.grid(True, alpha=0.3, axis='y')

    # -------------------------------------------------------------------------
    # 6. STACKED AREA: Multiple Metrics Over Time
    # -------------------------------------------------------------------------
    ax6 = plt.subplot(3, 2, 6)

    # Normalize values to 0-1 scale for better visualization
    work_norm = df['work_hours'] / df['work_hours'].max()
    focus_norm = df['focus_score'] / 10
    mood_norm = df['mood'] / 10

    ax6.fill_between(range(len(df)), 0, work_norm, alpha=0.5, label='Work (normalized)')
    ax6.fill_between(range(len(df)), 0, focus_norm, alpha=0.5, label='Focus')
    ax6.fill_between(range(len(df)), 0, mood_norm, alpha=0.5, label='Mood')

    ax6.set_title('Productivity Trends (Normalized)', fontsize=14, fontweight='bold')
    ax6.set_xlabel('Day')
    ax6.set_ylabel('Normalized Score (0-1)')
    ax6.legend(loc='upper right')
    ax6.grid(True, alpha=0.3)

    # -------------------------------------------------------------------------
    # Adjust layout and save
    # -------------------------------------------------------------------------
    plt.tight_layout()
    plt.savefig('productivity_dashboard.png', dpi=300, bbox_inches='tight')
    print("✅ Dashboard saved to productivity_dashboard.png")

    # Show the plot
    plt.show()

# =============================================================================
# MAIN PROGRAM
# =============================================================================

def main():
    """
    Main function to run the analysis
    """

    print("\n" + "=" * 60)
    print("PERSONAL DATA DASHBOARD")
    print("=" * 60 + "\n")

    # Generate sample data
    df = generate_sample_data()

    # Show first few rows
    print("📋 Sample of the data:")
    print(df.head(10).to_string(index=False))
    print(f"\n... and {len(df) - 10} more rows\n")

    # Analyze the data
    analyze_data(df)

    # Create visualizations
    create_visualizations(df)

    print("\n" + "=" * 60)
    print("✅ ANALYSIS COMPLETE!")
    print("=" * 60)
    print("\nGenerated files:")
    print("  📄 productivity_data.csv - Raw data")
    print("  📊 productivity_dashboard.png - Visual dashboard")
    print("\nNext steps:")
    print("  1. Open productivity_dashboard.png to see your charts")
    print("  2. Edit productivity_data.csv to add your own data")
    print("  3. Run this script again to see updated charts!")
    print("\n")

if __name__ == "__main__":
    main()
