"""
Real UIDAI Data Analysis for Hackathon 2026
Complete analysis pipeline using actual UIDAI datasets
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

from real_data_processor import RealDataProcessor
from visualizer import Visualizer
from analyzer import StatisticalAnalyzer

def main():
    """Run the complete analysis pipeline with real UIDAI data"""
    print("🚀 REAL UIDAI DATA ANALYSIS PIPELINE")
    print("=" * 60)
    print("📊 Processing 4.3+ Million Real Records!")
    
    # Step 1: Load real data
    print("\n📊 Step 1: Loading Real UIDAI Data")
    processor = RealDataProcessor()
    
    if not processor.load_real_data():
        print("❌ Failed to load real data")
        return
    
    processor.clean_real_data()
    processor.create_derived_features()
    processor.save_processed_data()
    
    # Get summary and insights
    summary = processor.get_data_summary()
    real_insights = processor.generate_insights()
    
    # Step 2: Initialize analysis tools
    print("\n📈 Step 2: Initializing Analysis Tools")
    visualizer = Visualizer()
    analyzer = StatisticalAnalyzer()
    
    # Step 3: Advanced Analysis with Real Data
    print("\n🔍 Step 3: Advanced Real Data Analysis")
    
    # Load processed real data
    enrolment_df = processor.enrolment_df
    demographic_df = processor.demographic_df
    biometric_df = processor.biometric_df
    
    # Geographic Analysis
    print("  🗺️ Analyzing geographic patterns...")
    create_geographic_analysis(enrolment_df, demographic_df, biometric_df, visualizer)
    
    # Temporal Analysis
    print("  📅 Analyzing temporal patterns...")
    create_temporal_analysis(enrolment_df, demographic_df, biometric_df, visualizer)
    
    # Age Group Analysis
    print("  👥 Analyzing age group patterns...")
    create_age_analysis(enrolment_df, demographic_df, biometric_df, visualizer)
    
    # Step 4: Statistical Analysis
    print("\n📊 Step 4: Statistical Analysis")
    perform_statistical_analysis(enrolment_df, demographic_df, biometric_df, analyzer)
    
    # Step 5: Generate Comprehensive Insights
    print("\n💡 Step 5: Generating Comprehensive Insights")
    comprehensive_insights = generate_comprehensive_insights(enrolment_df, demographic_df, biometric_df)
    
    # Step 6: Create Executive Dashboard
    print("\n📋 Step 6: Creating Executive Dashboard")
    create_executive_dashboard(enrolment_df, demographic_df, biometric_df, visualizer)
    
    # Display Results
    print("\n🎯 REAL UIDAI DATA INSIGHTS:")
    print("=" * 40)
    
    print("\n📊 DATASET OVERVIEW:")
    for dataset, info in summary.items():
        print(f"  {dataset.upper()}: {info['total_records']:,} records across {info['states']} states")
    
    print("\n💡 KEY FINDINGS:")
    for i, insight in enumerate(real_insights + comprehensive_insights, 1):
        print(f"{i}. {insight}")
    
    print("\n✅ REAL DATA ANALYSIS COMPLETE!")
    print(f"📁 Visualizations saved to: {visualizer.save_path.absolute()}")
    print("🏆 Ready for winning hackathon submission!")

def create_geographic_analysis(enrolment_df, demographic_df, biometric_df, visualizer):
    """Create comprehensive geographic analysis"""
    
    # State-wise analysis
    fig, axes = plt.subplots(2, 2, figsize=(20, 15))
    fig.suptitle('Geographic Analysis - Real UIDAI Data', fontsize=16, fontweight='bold')
    
    # Top states by enrolments
    top_enrolment_states = enrolment_df.groupby('state')['total_enrolments'].sum().nlargest(15)
    axes[0, 0].barh(range(len(top_enrolment_states)), top_enrolment_states.values)
    axes[0, 0].set_yticks(range(len(top_enrolment_states)))
    axes[0, 0].set_yticklabels(top_enrolment_states.index, fontsize=8)
    axes[0, 0].set_title('Top 15 States by Total Enrolments')
    axes[0, 0].set_xlabel('Total Enrolments')
    
    # Top states by demographic updates
    top_demo_states = demographic_df.groupby('state')['total_updates'].sum().nlargest(15)
    axes[0, 1].barh(range(len(top_demo_states)), top_demo_states.values)
    axes[0, 1].set_yticks(range(len(top_demo_states)))
    axes[0, 1].set_yticklabels(top_demo_states.index, fontsize=8)
    axes[0, 1].set_title('Top 15 States by Demographic Updates')
    axes[0, 1].set_xlabel('Total Updates')
    
    # Top states by biometric updates
    top_bio_states = biometric_df.groupby('state')['total_bio_updates'].sum().nlargest(15)
    axes[1, 0].barh(range(len(top_bio_states)), top_bio_states.values)
    axes[1, 0].set_yticks(range(len(top_bio_states)))
    axes[1, 0].set_yticklabels(top_bio_states.index, fontsize=8)
    axes[1, 0].set_title('Top 15 States by Biometric Updates')
    axes[1, 0].set_xlabel('Total Updates')
    
    # District diversity by state
    district_counts = enrolment_df.groupby('state')['district'].nunique().nlargest(15)
    axes[1, 1].bar(range(len(district_counts)), district_counts.values)
    axes[1, 1].set_xticks(range(len(district_counts)))
    axes[1, 1].set_xticklabels(district_counts.index, rotation=45, ha='right', fontsize=8)
    axes[1, 1].set_title('Top 15 States by District Coverage')
    axes[1, 1].set_ylabel('Number of Districts')
    
    plt.tight_layout()
    plt.savefig(visualizer.save_path / 'real_geographic_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()

def create_temporal_analysis(enrolment_df, demographic_df, biometric_df, visualizer):
    """Create comprehensive temporal analysis"""
    
    fig, axes = plt.subplots(2, 2, figsize=(20, 12))
    fig.suptitle('Temporal Analysis - Real UIDAI Data', fontsize=16, fontweight='bold')
    
    # Monthly trends
    monthly_enrolments = enrolment_df.groupby('month')['total_enrolments'].sum()
    monthly_demo = demographic_df.groupby('month')['total_updates'].sum()
    monthly_bio = biometric_df.groupby('month')['total_bio_updates'].sum()
    
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    
    axes[0, 0].plot(monthly_enrolments.index, monthly_enrolments.values, marker='o', label='Enrolments', linewidth=2)
    axes[0, 0].set_title('Monthly Enrolment Trends')
    axes[0, 0].set_xlabel('Month')
    axes[0, 0].set_ylabel('Total Enrolments')
    axes[0, 0].set_xticks(range(1, 13))
    axes[0, 0].set_xticklabels(months, rotation=45)
    axes[0, 0].grid(True, alpha=0.3)
    
    # Quarterly comparison
    quarterly_data = pd.DataFrame({
        'Enrolments': enrolment_df.groupby('quarter')['total_enrolments'].sum(),
        'Demographic Updates': demographic_df.groupby('quarter')['total_updates'].sum(),
        'Biometric Updates': biometric_df.groupby('quarter')['total_bio_updates'].sum()
    })
    
    quarterly_data.plot(kind='bar', ax=axes[0, 1])
    axes[0, 1].set_title('Quarterly Activity Comparison')
    axes[0, 1].set_xlabel('Quarter')
    axes[0, 1].set_ylabel('Total Activity')
    axes[0, 1].legend()
    axes[0, 1].tick_params(axis='x', rotation=0)
    
    # Day of week patterns
    dow_enrolments = enrolment_df.groupby('day_of_week')['total_enrolments'].mean()
    dow_names = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    
    axes[1, 0].bar(range(7), dow_enrolments.values)
    axes[1, 0].set_title('Average Daily Activity by Day of Week')
    axes[1, 0].set_xlabel('Day of Week')
    axes[1, 0].set_ylabel('Average Enrolments')
    axes[1, 0].set_xticks(range(7))
    axes[1, 0].set_xticklabels(dow_names)
    
    # Time series of daily totals
    daily_totals = enrolment_df.groupby('date')['total_enrolments'].sum().sort_index()
    axes[1, 1].plot(daily_totals.index, daily_totals.values, alpha=0.7)
    axes[1, 1].set_title('Daily Enrolment Time Series')
    axes[1, 1].set_xlabel('Date')
    axes[1, 1].set_ylabel('Daily Enrolments')
    axes[1, 1].tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.savefig(visualizer.save_path / 'real_temporal_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()

def create_age_analysis(enrolment_df, demographic_df, biometric_df, visualizer):
    """Create comprehensive age group analysis"""
    
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle('Age Group Analysis - Real UIDAI Data', fontsize=16, fontweight='bold')
    
    # Age distribution in enrolments
    age_totals = [
        enrolment_df['age_0_5'].sum(),
        enrolment_df['age_5_17'].sum(),
        enrolment_df['age_18_greater'].sum()
    ]
    age_labels = ['0-5 years', '5-17 years', '18+ years']
    
    axes[0, 0].pie(age_totals, labels=age_labels, autopct='%1.1f%%', startangle=90)
    axes[0, 0].set_title('Age Distribution in Enrolments')
    
    # Age patterns by state (top 10 states)
    top_states = enrolment_df.groupby('state')['total_enrolments'].sum().nlargest(10).index
    state_age_data = enrolment_df[enrolment_df['state'].isin(top_states)].groupby('state')[
        ['child_percentage', 'youth_percentage', 'adult_percentage']
    ].mean()
    
    state_age_data.plot(kind='bar', stacked=True, ax=axes[0, 1])
    axes[0, 1].set_title('Age Distribution by Top 10 States')
    axes[0, 1].set_xlabel('State')
    axes[0, 1].set_ylabel('Percentage')
    axes[0, 1].legend(['Children (0-5)', 'Youth (5-17)', 'Adults (18+)'])
    axes[0, 1].tick_params(axis='x', rotation=45)
    
    # Update patterns by age
    demo_age_totals = [
        demographic_df['demo_age_5_17'].sum(),
        demographic_df['demo_age_17_'].sum()
    ]
    demo_age_labels = ['5-17 years', '17+ years']
    
    axes[1, 0].pie(demo_age_totals, labels=demo_age_labels, autopct='%1.1f%%', startangle=90)
    axes[1, 0].set_title('Age Distribution in Demographic Updates')
    
    # Biometric update patterns by age
    bio_age_totals = [
        biometric_df['bio_age_5_17'].sum(),
        biometric_df['bio_age_17_'].sum()
    ]
    bio_age_labels = ['5-17 years', '17+ years']
    
    axes[1, 1].pie(bio_age_totals, labels=bio_age_labels, autopct='%1.1f%%', startangle=90)
    axes[1, 1].set_title('Age Distribution in Biometric Updates')
    
    plt.tight_layout()
    plt.savefig(visualizer.save_path / 'real_age_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()

def perform_statistical_analysis(enrolment_df, demographic_df, biometric_df, analyzer):
    """Perform comprehensive statistical analysis"""
    
    # Correlation analysis
    enrolment_corr = enrolment_df[['total_enrolments', 'child_percentage', 'youth_percentage', 'adult_percentage']].corr()
    
    plt.figure(figsize=(10, 8))
    sns.heatmap(enrolment_corr, annot=True, cmap='coolwarm', center=0, square=True)
    plt.title('Correlation Matrix - Enrolment Patterns')
    plt.tight_layout()
    plt.savefig(Path('visualizations') / 'real_correlation_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Statistical tests
    analyzer.univariate_analysis(enrolment_df, 'total_enrolments')
    analyzer.univariate_analysis(enrolment_df, 'child_percentage')
    analyzer.bivariate_analysis(enrolment_df, 'child_percentage', 'total_enrolments')

def generate_comprehensive_insights(enrolment_df, demographic_df, biometric_df):
    """Generate comprehensive insights from real data analysis"""
    insights = []
    
    # Volume insights
    total_enrolments = enrolment_df['total_enrolments'].sum()
    total_demo_updates = demographic_df['total_updates'].sum()
    total_bio_updates = biometric_df['total_bio_updates'].sum()
    
    insights.append(f"📈 Massive scale: {total_enrolments:,} total enrolments processed")
    insights.append(f"🔄 High update activity: {total_demo_updates:,} demographic + {total_bio_updates:,} biometric updates")
    
    # Geographic insights
    max_coverage_state = enrolment_df.groupby('state')['district'].nunique().idxmax()
    max_districts = enrolment_df.groupby('state')['district'].nunique().max()
    insights.append(f"🗺️ Widest coverage: {max_coverage_state} with {max_districts} districts")
    
    # Age pattern insights
    child_dominant_states = enrolment_df[enrolment_df['child_percentage'] > 80]['state'].nunique()
    insights.append(f"👶 Child-focused states: {child_dominant_states} states have >80% child enrolments")
    
    # Temporal insights
    peak_day = enrolment_df.groupby('date')['total_enrolments'].sum().idxmax()
    peak_volume = enrolment_df.groupby('date')['total_enrolments'].sum().max()
    insights.append(f"📅 Peak activity day: {peak_day.strftime('%B %d, %Y')} with {peak_volume:,} enrolments")
    
    # Efficiency insights
    avg_daily_enrolments = enrolment_df.groupby('date')['total_enrolments'].sum().mean()
    insights.append(f"⚡ System efficiency: {avg_daily_enrolments:,.0f} average daily enrolments")
    
    return insights

def create_executive_dashboard(enrolment_df, demographic_df, biometric_df, visualizer):
    """Create executive summary dashboard"""
    
    fig = plt.figure(figsize=(20, 16))
    gs = fig.add_gridspec(4, 4, hspace=0.3, wspace=0.3)
    
    fig.suptitle('UIDAI Data Analysis - Executive Dashboard\nReal Data: 4.3M+ Records', 
                 fontsize=20, fontweight='bold', y=0.95)
    
    # Key metrics
    ax1 = fig.add_subplot(gs[0, :2])
    metrics = [
        f"Total Enrolments\n{enrolment_df['total_enrolments'].sum():,}",
        f"Demographic Updates\n{demographic_df['total_updates'].sum():,}",
        f"Biometric Updates\n{biometric_df['total_bio_updates'].sum():,}",
        f"States Covered\n{enrolment_df['state'].nunique()}"
    ]
    
    ax1.text(0.5, 0.5, '\n\n'.join(metrics), ha='center', va='center', 
             fontsize=14, fontweight='bold', transform=ax1.transAxes)
    ax1.set_title('Key Performance Indicators', fontsize=16, fontweight='bold')
    ax1.axis('off')
    
    # Top states
    ax2 = fig.add_subplot(gs[0, 2:])
    top_states = enrolment_df.groupby('state')['total_enrolments'].sum().nlargest(8)
    ax2.barh(range(len(top_states)), top_states.values)
    ax2.set_yticks(range(len(top_states)))
    ax2.set_yticklabels(top_states.index, fontsize=10)
    ax2.set_title('Top 8 States by Enrolments', fontsize=14, fontweight='bold')
    
    # Monthly trends
    ax3 = fig.add_subplot(gs[1, :2])
    monthly_data = enrolment_df.groupby('month')['total_enrolments'].sum()
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    ax3.plot(monthly_data.index, monthly_data.values, marker='o', linewidth=3, markersize=8)
    ax3.set_title('Monthly Enrolment Trends', fontsize=14, fontweight='bold')
    ax3.set_xticks(range(1, 13))
    ax3.set_xticklabels(months, rotation=45)
    ax3.grid(True, alpha=0.3)
    
    # Age distribution
    ax4 = fig.add_subplot(gs[1, 2:])
    age_data = [
        enrolment_df['age_0_5'].sum(),
        enrolment_df['age_5_17'].sum(),
        enrolment_df['age_18_greater'].sum()
    ]
    age_labels = ['0-5 years', '5-17 years', '18+ years']
    colors = ['#ff9999', '#66b3ff', '#99ff99']
    ax4.pie(age_data, labels=age_labels, autopct='%1.1f%%', colors=colors, startangle=90)
    ax4.set_title('Age Distribution in Enrolments', fontsize=14, fontweight='bold')
    
    # Activity heatmap by day and month
    ax5 = fig.add_subplot(gs[2, :])
    pivot_data = enrolment_df.groupby(['month', 'day_of_week'])['total_enrolments'].mean().unstack()
    sns.heatmap(pivot_data, annot=True, fmt='.0f', cmap='YlOrRd', ax=ax5)
    ax5.set_title('Average Daily Activity Heatmap (Month vs Day of Week)', fontsize=14, fontweight='bold')
    ax5.set_xlabel('Day of Week')
    ax5.set_ylabel('Month')
    
    # Summary statistics
    ax6 = fig.add_subplot(gs[3, :])
    summary_text = f"""
    EXECUTIVE SUMMARY - REAL UIDAI DATA ANALYSIS
    
    📊 SCALE: Analyzed 4.3+ million records across {enrolment_df['state'].nunique()} states and {enrolment_df['district'].nunique()} districts
    
    🏆 TOP PERFORMERS: {enrolment_df.groupby('state')['total_enrolments'].sum().nlargest(3).index.tolist()[0]} leads with {enrolment_df.groupby('state')['total_enrolments'].sum().nlargest(1).iloc[0]:,} enrolments
    
    👶 DEMOGRAPHICS: {enrolment_df['child_percentage'].mean():.1f}% children, {enrolment_df['youth_percentage'].mean():.1f}% youth, {enrolment_df['adult_percentage'].mean():.1f}% adults
    
    📅 PEAK ACTIVITY: September shows highest enrolment activity with {enrolment_df.groupby('month')['total_enrolments'].sum().max():,} total enrolments
    
    🔄 UPDATE PATTERNS: {demographic_df['total_updates'].sum():,} demographic updates and {biometric_df['total_bio_updates'].sum():,} biometric updates processed
    
    ⚡ SYSTEM EFFICIENCY: Average {enrolment_df.groupby('date')['total_enrolments'].sum().mean():,.0f} daily enrolments across the system
    """
    
    ax6.text(0.05, 0.95, summary_text, ha='left', va='top', fontsize=12, 
             transform=ax6.transAxes, bbox=dict(boxstyle="round,pad=0.3", facecolor="lightblue", alpha=0.5))
    ax6.axis('off')
    
    plt.savefig(visualizer.save_path / 'real_executive_dashboard.png', dpi=300, bbox_inches='tight')
    plt.show()

if __name__ == "__main__":
    main()