"""
Statistical analysis utilities for UIDAI Hackathon 2026
"""

import pandas as pd
import numpy as np
from scipy import stats
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import warnings
warnings.filterwarnings('ignore')

class StatisticalAnalyzer:
    """Class for performing statistical analysis on UIDAI data"""
    
    def __init__(self):
        self.results = {}
    
    def univariate_analysis(self, df: pd.DataFrame, column: str):
        """Perform univariate analysis on a single column"""
        if df[column].dtype in ['int64', 'float64']:
            # Numerical analysis
            analysis = {
                'type': 'numerical',
                'count': df[column].count(),
                'mean': df[column].mean(),
                'median': df[column].median(),
                'std': df[column].std(),
                'min': df[column].min(),
                'max': df[column].max(),
                'skewness': stats.skew(df[column].dropna()),
                'kurtosis': stats.kurtosis(df[column].dropna()),
                'missing_values': df[column].isnull().sum(),
                'unique_values': df[column].nunique()
            }
        else:
            # Categorical analysis
            analysis = {
                'type': 'categorical',
                'count': df[column].count(),
                'unique_values': df[column].nunique(),
                'most_frequent': df[column].mode().iloc[0] if not df[column].mode().empty else None,
                'missing_values': df[column].isnull().sum(),
                'value_counts': df[column].value_counts().to_dict()
            }
        
        self.results[f'univariate_{column}'] = analysis
        return analysis
    
    def bivariate_analysis(self, df: pd.DataFrame, col1: str, col2: str):
        """Perform bivariate analysis between two columns"""
        analysis = {}
        
        # Check data types
        col1_numeric = df[col1].dtype in ['int64', 'float64']
        col2_numeric = df[col2].dtype in ['int64', 'float64']
        
        if col1_numeric and col2_numeric:
            # Both numerical - correlation analysis
            correlation = df[col1].corr(df[col2])
            analysis = {
                'type': 'numerical_numerical',
                'correlation': correlation,
                'correlation_strength': self._interpret_correlation(correlation)
            }
            
        elif col1_numeric or col2_numeric:
            # One numerical, one categorical - group analysis
            num_col = col1 if col1_numeric else col2
            cat_col = col2 if col1_numeric else col1
            
            grouped = df.groupby(cat_col)[num_col].agg(['mean', 'median', 'std', 'count'])
            analysis = {
                'type': 'numerical_categorical',
                'group_statistics': grouped.to_dict(),
                'anova_p_value': self._perform_anova(df, num_col, cat_col)
            }
            
        else:
            # Both categorical - contingency table
            contingency = pd.crosstab(df[col1], df[col2])
            chi2, p_value, dof, expected = stats.chi2_contingency(contingency)
            
            analysis = {
                'type': 'categorical_categorical',
                'contingency_table': contingency.to_dict(),
                'chi2_statistic': chi2,
                'p_value': p_value,
                'degrees_of_freedom': dof
            }
        
        self.results[f'bivariate_{col1}_{col2}'] = analysis
        return analysis
    
    def trivariate_analysis(self, df: pd.DataFrame, col1: str, col2: str, col3: str):
        """Perform trivariate analysis on three columns"""
        # Create interaction terms and analyze
        analysis = {
            'columns': [col1, col2, col3],
            'three_way_crosstab': None,
            'interaction_effects': None
        }
        
        # If all categorical, create 3-way crosstab
        all_categorical = all(df[col].dtype not in ['int64', 'float64'] for col in [col1, col2, col3])
        
        if all_categorical:
            # Three-way contingency table
            three_way = df.groupby([col1, col2, col3]).size().unstack(fill_value=0)
            analysis['three_way_crosstab'] = three_way.to_dict()
        
        # TODO: Add more sophisticated trivariate analysis
        # - Multiple regression
        # - ANOVA with interaction terms
        # - 3D clustering
        
        self.results[f'trivariate_{col1}_{col2}_{col3}'] = analysis
        return analysis
    
    def detect_anomalies(self, df: pd.DataFrame, column: str, method: str = 'iqr'):
        """Detect anomalies in a numerical column"""
        if df[column].dtype not in ['int64', 'float64']:
            return None
        
        if method == 'iqr':
            Q1 = df[column].quantile(0.25)
            Q3 = df[column].quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            
            anomalies = df[(df[column] < lower_bound) | (df[column] > upper_bound)]
            
        elif method == 'zscore':
            z_scores = np.abs(stats.zscore(df[column].dropna()))
            anomalies = df[z_scores > 3]
        
        analysis = {
            'method': method,
            'total_anomalies': len(anomalies),
            'anomaly_percentage': (len(anomalies) / len(df)) * 100,
            'anomaly_indices': anomalies.index.tolist()
        }
        
        self.results[f'anomalies_{column}'] = analysis
        return analysis
    
    def cluster_analysis(self, df: pd.DataFrame, columns: list, n_clusters: int = 3):
        """Perform clustering analysis on selected columns"""
        # Select only numerical columns
        numeric_data = df[columns].select_dtypes(include=[np.number])
        
        if numeric_data.empty:
            return None
        
        # Standardize the data
        scaler = StandardScaler()
        scaled_data = scaler.fit_transform(numeric_data.dropna())
        
        # Perform K-means clustering
        kmeans = KMeans(n_clusters=n_clusters, random_state=42)
        clusters = kmeans.fit_predict(scaled_data)
        
        # PCA for visualization
        pca = PCA(n_components=2)
        pca_data = pca.fit_transform(scaled_data)
        
        analysis = {
            'n_clusters': n_clusters,
            'cluster_centers': kmeans.cluster_centers_.tolist(),
            'inertia': kmeans.inertia_,
            'pca_explained_variance': pca.explained_variance_ratio_.tolist(),
            'cluster_labels': clusters.tolist()
        }
        
        self.results['cluster_analysis'] = analysis
        return analysis
    
    def _interpret_correlation(self, correlation: float) -> str:
        """Interpret correlation strength"""
        abs_corr = abs(correlation)
        if abs_corr >= 0.7:
            return "Strong"
        elif abs_corr >= 0.3:
            return "Moderate"
        else:
            return "Weak"
    
    def _perform_anova(self, df: pd.DataFrame, num_col: str, cat_col: str) -> float:
        """Perform ANOVA test"""
        try:
            groups = [group[num_col].dropna() for name, group in df.groupby(cat_col)]
            f_stat, p_value = stats.f_oneway(*groups)
            return p_value
        except:
            return None
    
    def generate_insights(self) -> list:
        """Generate key insights from all analyses"""
        insights = []
        
        # TODO: Implement insight generation logic based on results
        # - Identify significant correlations
        # - Highlight anomalies
        # - Summarize cluster characteristics
        # - Point out interesting patterns
        
        return insights
    
    def get_summary_report(self) -> dict:
        """Generate a comprehensive summary report"""
        return {
            'total_analyses': len(self.results),
            'analysis_types': list(set([key.split('_')[0] for key in self.results.keys()])),
            'key_insights': self.generate_insights(),
            'detailed_results': self.results
        }

if __name__ == "__main__":
    analyzer = StatisticalAnalyzer()
    print("Statistical analyzer initialized. Ready for analysis!")