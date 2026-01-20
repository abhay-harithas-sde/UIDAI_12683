"""
Visualization utilities for UIDAI Hackathon 2026
"""

import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
from pathlib import Path

class Visualizer:
    """Class for creating visualizations for the hackathon"""
    
    def __init__(self, save_path: str = "visualizations"):
        self.save_path = Path(save_path)
        self.save_path.mkdir(parents=True, exist_ok=True)
        
        # Set up matplotlib style
        plt.style.use('default')
        sns.set_palette('husl')
        
    def plot_demographic_distribution(self, df: pd.DataFrame, column: str, title: str = None):
        """Create demographic distribution plots"""
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        
        # Bar plot
        df[column].value_counts().plot(kind='bar', ax=ax1)
        ax1.set_title(f'{title or column} - Count Distribution')
        ax1.set_xlabel(column)
        ax1.set_ylabel('Count')
        
        # Pie chart
        df[column].value_counts().plot(kind='pie', ax=ax2, autopct='%1.1f%%')
        ax2.set_title(f'{title or column} - Percentage Distribution')
        
        plt.tight_layout()
        plt.savefig(self.save_path / f'{column}_distribution.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    def plot_time_series(self, df: pd.DataFrame, date_col: str, value_col: str, title: str = None):
        """Create time series plots"""
        fig = px.line(df, x=date_col, y=value_col, 
                     title=title or f'{value_col} over time')
        
        fig.update_layout(
            xaxis_title=date_col,
            yaxis_title=value_col,
            hovermode='x unified'
        )
        
        fig.write_html(self.save_path / f'{value_col}_timeseries.html')
        fig.show()
    
    def plot_correlation_matrix(self, df: pd.DataFrame, title: str = "Correlation Matrix"):
        """Create correlation heatmap"""
        # Select only numeric columns
        numeric_df = df.select_dtypes(include=[np.number])
        
        plt.figure(figsize=(12, 10))
        correlation_matrix = numeric_df.corr()
        
        sns.heatmap(correlation_matrix, 
                   annot=True, 
                   cmap='coolwarm', 
                   center=0,
                   square=True,
                   fmt='.2f')
        
        plt.title(title)
        plt.tight_layout()
        plt.savefig(self.save_path / 'correlation_matrix.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    def plot_geographic_distribution(self, df: pd.DataFrame, state_col: str, value_col: str):
        """Create geographic distribution plots"""
        # State-wise aggregation
        state_data = df.groupby(state_col)[value_col].sum().reset_index()
        
        # Bar plot
        plt.figure(figsize=(15, 8))
        plt.subplot(2, 1, 1)
        state_data.nlargest(20, value_col).plot(x=state_col, y=value_col, kind='bar')
        plt.title(f'Top 20 States by {value_col}')
        plt.xticks(rotation=45)
        
        # Map visualization (if geographic coordinates available)
        # TODO: Add choropleth map using plotly
        
        plt.tight_layout()
        plt.savefig(self.save_path / 'geographic_distribution.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    def create_dashboard_summary(self, insights: dict):
        """Create a summary dashboard with key insights"""
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=('Key Metrics', 'Trends', 'Distribution', 'Insights'),
            specs=[[{"type": "indicator"}, {"type": "scatter"}],
                   [{"type": "bar"}, {"type": "table"}]]
        )
        
        # TODO: Add specific visualizations based on insights
        
        fig.update_layout(
            title_text="UIDAI Data Analysis Dashboard",
            showlegend=False,
            height=800
        )
        
        fig.write_html(self.save_path / 'dashboard.html')
        fig.show()
    
    def save_all_plots(self):
        """Save all generated plots"""
        print(f"All visualizations saved to: {self.save_path.absolute()}")

if __name__ == "__main__":
    # Example usage
    viz = Visualizer()
    print("Visualizer initialized. Ready to create plots!")