"""
Main analysis script for UIDAI Hackathon 2026
Demonstrates the complete analysis workflow
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

from data_processor import DataProcessor
from visualizer import Visualizer
from analyzer import StatisticalAnalyzer

def main():
    """Run the complete analysis pipeline"""
    print("🚀 Starting UIDAI Data Analysis Pipeline")
    print("=" * 50)
    
    # Step 1: Load and process data
    print("\n📊 Step 1: Data Processing")
    processor = DataProcessor()
    
    if not processor.load_raw_data():
        print("❌ Failed to load data. Please ensure datasets are in data/raw/")
        return
    
    processor.clean_data()
    processor.create_derived_features()
    processor.save_processed_data()
    
    # Step 2: Initialize analysis tools
    print("\n📈 Step 2: Initializing Analysis Tools")
    visualizer = Visualizer()
    analyzer = StatisticalAnalyzer()
    
    # Step 3: Univariate Analysis
    print("\n🔍 Step 3: Univariate Analysis")
    
    # Analyze enrolment data
    print("  Analyzing enrolment patterns...")
    visualizer.plot_demographic_distribution(
        processor.enrolment_df, 'state', 'State-wise Enrolment Distribution'
    )
    
    visualizer.plot_demographic_distribution(
        processor.enrolment_df, 'age_group', 'Age Group Distribution'
    )
    
    visualizer.plot_demographic_distribution(
        processor.enrolment_df, 'gender', 'Gender Distribution'
    )
    
    # Time series analysis
    monthly_enrolments = processor.enrolment_df.groupby(
        processor.enrolment_df['enrolment_date'].dt.to_period('M')
    ).size().reset_index()
    monthly_enrolments['enrolment_date'] = monthly_enrolments['enrolment_date'].astype(str)
    monthly_enrolments.columns = ['month', 'count']
    
    visualizer.plot_time_series(
        monthly_enrolments, 'month', 'count', 'Monthly Enrolment Trends'
    )
    
    # Step 4: Bivariate Analysis
    print("\n🔗 Step 4: Bivariate Analysis")
    
    # Correlation analysis
    visualizer.plot_correlation_matrix(
        processor.enrolment_df.select_dtypes(include=[np.number]),
        "Enrolment Data Correlations"
    )
    
    # Age vs Processing time analysis
    age_processing = processor.enrolment_df.groupby('age_group')['processing_time_days'].agg([
        'mean', 'median', 'std'
    ]).reset_index()
    
    plt.figure(figsize=(12, 6))
    plt.bar(age_processing['age_group'], age_processing['mean'])
    plt.title('Average Processing Time by Age Group')
    plt.xlabel('Age Group')
    plt.ylabel('Processing Time (Days)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(visualizer.save_path / 'age_processing_time.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Step 5: Statistical Analysis
    print("\n📊 Step 5: Statistical Analysis")
    
    # Perform statistical tests
    analyzer.univariate_analysis(processor.enrolment_df, 'quality_score')
    analyzer.univariate_analysis(processor.enrolment_df, 'processing_time_days')
    analyzer.bivariate_analysis(processor.enrolment_df, 'age_numeric', 'processing_time_days')
    analyzer.bivariate_analysis(processor.enrolment_df, 'urban_rural', 'quality_score')
    
    # Anomaly detection
    analyzer.detect_anomalies(processor.enrolment_df, 'processing_time_days')
    analyzer.detect_anomalies(processor.enrolment_df, 'quality_score')
    
    # Step 6: Key Insights Generation
    print("\n💡 Step 6: Generating Key Insights")
    
    insights = generate_key_insights(processor, analyzer)
    
    print("\n🎯 KEY FINDINGS:")
    for i, insight in enumerate(insights, 1):
        print(f"{i}. {insight}")
    
    # Step 7: Create Summary Dashboard
    print("\n📋 Step 7: Creating Summary Dashboard")
    create_summary_dashboard(processor, visualizer)
    
    print("\n✅ Analysis Complete!")
    print(f"📁 Visualizations saved to: {visualizer.save_path.absolute()}")
    print(f"📁 Processed data saved to: {processor.processed_path.absolute()}")

def generate_key_insights(processor, analyzer):
    """Generate key insights from the analysis"""
    insights = []
    
    # Demographic insights
    top_states = processor.enrolment_df['state'].value_counts().head(3)
    insights.append(f"Top 3 states by enrolment: {', '.join(top_states.index.tolist())}")
    
    # Gender distribution
    gender_dist = processor.enrolment_df['gender'].value_counts(normalize=True) * 100
    insights.append(f"Gender distribution: Male {gender_dist['Male']:.1f}%, Female {gender_dist['Female']:.1f}%")
    
    # Urban vs Rural
    rural_pct = (processor.enrolment_df['urban_rural'] == 'Rural').mean() * 100
    insights.append(f"Rural enrolments account for {rural_pct:.1f}% of total enrolments")
    
    # Processing efficiency
    avg_processing = processor.enrolment_df['processing_time_days'].mean()
    insights.append(f"Average processing time: {avg_processing:.1f} days")
    
    # Quality scores
    avg_quality = processor.enrolment_df['quality_score'].mean()
    insights.append(f"Average quality score: {avg_quality:.1f}/100")
    
    # Seasonal patterns
    seasonal_data = processor.enrolment_df.groupby('quarter').size()
    peak_quarter = seasonal_data.idxmax()
    insights.append(f"Peak enrolment period: Q{peak_quarter} with {seasonal_data[peak_quarter]:,} enrolments")
    
    # Update patterns
    if hasattr(processor, 'demographic_df'):
        top_update_reason = processor.demographic_df['update_reason'].value_counts().index[0]
        insights.append(f"Most common demographic update reason: {top_update_reason}")
    
    # Biometric insights
    if hasattr(processor, 'biometric_df'):
        avg_success_rate = processor.biometric_df['success_rate'].mean()
        insights.append(f"Average biometric update success rate: {avg_success_rate:.1f}%")
    
    return insights

def create_summary_dashboard(processor, visualizer):
    """Create a comprehensive summary dashboard"""
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    fig.suptitle('UIDAI Data Analysis Dashboard', fontsize=16, fontweight='bold')
    
    # 1. State-wise distribution
    top_states = processor.enrolment_df['state'].value_counts().head(10)
    axes[0, 0].bar(range(len(top_states)), top_states.values)
    axes[0, 0].set_title('Top 10 States by Enrolment')
    axes[0, 0].set_xticks(range(len(top_states)))
    axes[0, 0].set_xticklabels(top_states.index, rotation=45, ha='right')
    
    # 2. Age group distribution
    age_dist = processor.enrolment_df['age_group'].value_counts()
    axes[0, 1].pie(age_dist.values, labels=age_dist.index, autopct='%1.1f%%')
    axes[0, 1].set_title('Age Group Distribution')
    
    # 3. Monthly trends
    monthly_data = processor.enrolment_df.groupby('month').size()
    axes[0, 2].plot(monthly_data.index, monthly_data.values, marker='o')
    axes[0, 2].set_title('Monthly Enrolment Trends')
    axes[0, 2].set_xlabel('Month')
    axes[0, 2].set_ylabel('Enrolments')
    
    # 4. Processing time distribution
    axes[1, 0].hist(processor.enrolment_df['processing_time_days'], bins=30, alpha=0.7)
    axes[1, 0].set_title('Processing Time Distribution')
    axes[1, 0].set_xlabel('Processing Time (Days)')
    axes[1, 0].set_ylabel('Frequency')
    
    # 5. Quality score distribution
    axes[1, 1].hist(processor.enrolment_df['quality_score'], bins=30, alpha=0.7, color='green')
    axes[1, 1].set_title('Quality Score Distribution')
    axes[1, 1].set_xlabel('Quality Score')
    axes[1, 1].set_ylabel('Frequency')
    
    # 6. Urban vs Rural
    urban_rural = processor.enrolment_df['urban_rural'].value_counts()
    axes[1, 2].bar(urban_rural.index, urban_rural.values, color=['skyblue', 'lightcoral'])
    axes[1, 2].set_title('Urban vs Rural Distribution')
    axes[1, 2].set_ylabel('Count')
    
    plt.tight_layout()
    plt.savefig(visualizer.save_path / 'summary_dashboard.png', dpi=300, bbox_inches='tight')
    plt.show()

if __name__ == "__main__":
    main()