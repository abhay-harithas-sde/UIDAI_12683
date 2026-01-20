"""
Real UIDAI Data Processor for Hackathon 2026
Processes the actual UIDAI datasets from the DATASET folder
"""

import pandas as pd
import numpy as np
from pathlib import Path
import logging
import glob

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class RealDataProcessor:
    """Process actual UIDAI datasets from the hackathon"""
    
    def __init__(self, dataset_path: str = "DATASET"):
        self.dataset_path = Path(dataset_path)
        self.processed_path = Path("data/processed")
        self.processed_path.mkdir(parents=True, exist_ok=True)
        
        # Dataset paths
        self.enrolment_path = self.dataset_path / "api_data_aadhar_enrolment" / "api_data_aadhar_enrolment"
        self.demographic_path = self.dataset_path / "api_data_aadhar_demographic" / "api_data_aadhar_demographic"
        self.biometric_path = self.dataset_path / "api_data_aadhar_biometric" / "api_data_aadhar_biometric"
        
    def load_real_data(self):
        """Load and combine all real UIDAI datasets"""
        try:
            logger.info("Loading real UIDAI datasets...")
            
            # Load enrolment data
            enrolment_files = glob.glob(str(self.enrolment_path / "*.csv"))
            logger.info(f"Found {len(enrolment_files)} enrolment files")
            
            enrolment_dfs = []
            for file in enrolment_files:
                df = pd.read_csv(file)
                enrolment_dfs.append(df)
            self.enrolment_df = pd.concat(enrolment_dfs, ignore_index=True)
            
            # Load demographic data
            demographic_files = glob.glob(str(self.demographic_path / "*.csv"))
            logger.info(f"Found {len(demographic_files)} demographic files")
            
            demographic_dfs = []
            for file in demographic_files:
                df = pd.read_csv(file)
                demographic_dfs.append(df)
            self.demographic_df = pd.concat(demographic_dfs, ignore_index=True)
            
            # Load biometric data
            biometric_files = glob.glob(str(self.biometric_path / "*.csv"))
            logger.info(f"Found {len(biometric_files)} biometric files")
            
            biometric_dfs = []
            for file in biometric_files:
                df = pd.read_csv(file)
                biometric_dfs.append(df)
            self.biometric_df = pd.concat(biometric_dfs, ignore_index=True)
            
            # Convert date columns
            self.enrolment_df['date'] = pd.to_datetime(self.enrolment_df['date'], format='%d-%m-%Y')
            self.demographic_df['date'] = pd.to_datetime(self.demographic_df['date'], format='%d-%m-%Y')
            self.biometric_df['date'] = pd.to_datetime(self.biometric_df['date'], format='%d-%m-%Y')
            
            logger.info("✅ Real UIDAI data loaded successfully!")
            logger.info(f"📊 Enrolment data shape: {self.enrolment_df.shape}")
            logger.info(f"📊 Demographic data shape: {self.demographic_df.shape}")
            logger.info(f"📊 Biometric data shape: {self.biometric_df.shape}")
            
            return True
            
        except Exception as e:
            logger.error(f"❌ Failed to load real data: {e}")
            return False
    
    def clean_real_data(self):
        """Clean and preprocess the real datasets"""
        logger.info("🧹 Cleaning real UIDAI data...")
        
        # Clean enrolment data
        self.enrolment_df = self._clean_enrolment_data(self.enrolment_df)
        
        # Clean demographic data
        self.demographic_df = self._clean_demographic_data(self.demographic_df)
        
        # Clean biometric data
        self.biometric_df = self._clean_biometric_data(self.biometric_df)
        
        logger.info("✅ Real data cleaning completed")
    
    def _clean_enrolment_data(self, df):
        """Clean enrolment dataset"""
        # Remove duplicates
        original_size = len(df)
        df = df.drop_duplicates()
        logger.info(f"Removed {original_size - len(df)} duplicate enrolment records")
        
        # Handle missing values
        df = df.dropna()
        
        # Ensure positive values
        df = df[(df['age_0_5'] >= 0) & (df['age_5_17'] >= 0) & (df['age_18_greater'] >= 0)]
        
        return df
    
    def _clean_demographic_data(self, df):
        """Clean demographic update dataset"""
        # Remove duplicates
        original_size = len(df)
        df = df.drop_duplicates()
        logger.info(f"Removed {original_size - len(df)} duplicate demographic records")
        
        # Handle missing values
        df = df.dropna()
        
        # Ensure positive values
        df = df[(df['demo_age_5_17'] >= 0) & (df['demo_age_17_'] >= 0)]
        
        return df
    
    def _clean_biometric_data(self, df):
        """Clean biometric update dataset"""
        # Remove duplicates
        original_size = len(df)
        df = df.drop_duplicates()
        logger.info(f"Removed {original_size - len(df)} duplicate biometric records")
        
        # Handle missing values
        df = df.dropna()
        
        # Ensure positive values
        df = df[(df['bio_age_5_17'] >= 0) & (df['bio_age_17_'] >= 0)]
        
        return df
    
    def create_derived_features(self):
        """Create new features for analysis"""
        logger.info("🔧 Creating derived features...")
        
        # Enrolment data features
        self.enrolment_df['total_enrolments'] = (
            self.enrolment_df['age_0_5'] + 
            self.enrolment_df['age_5_17'] + 
            self.enrolment_df['age_18_greater']
        )
        self.enrolment_df['child_percentage'] = (
            self.enrolment_df['age_0_5'] / self.enrolment_df['total_enrolments'] * 100
        )
        self.enrolment_df['youth_percentage'] = (
            self.enrolment_df['age_5_17'] / self.enrolment_df['total_enrolments'] * 100
        )
        self.enrolment_df['adult_percentage'] = (
            self.enrolment_df['age_18_greater'] / self.enrolment_df['total_enrolments'] * 100
        )
        
        # Add temporal features
        self.enrolment_df['year'] = self.enrolment_df['date'].dt.year
        self.enrolment_df['month'] = self.enrolment_df['date'].dt.month
        self.enrolment_df['quarter'] = self.enrolment_df['date'].dt.quarter
        self.enrolment_df['day_of_week'] = self.enrolment_df['date'].dt.dayofweek
        
        # Demographic data features
        self.demographic_df['total_updates'] = (
            self.demographic_df['demo_age_5_17'] + 
            self.demographic_df['demo_age_17_']
        )
        self.demographic_df['youth_update_percentage'] = (
            self.demographic_df['demo_age_5_17'] / self.demographic_df['total_updates'] * 100
        )
        self.demographic_df['adult_update_percentage'] = (
            self.demographic_df['demo_age_17_'] / self.demographic_df['total_updates'] * 100
        )
        
        # Add temporal features
        self.demographic_df['year'] = self.demographic_df['date'].dt.year
        self.demographic_df['month'] = self.demographic_df['date'].dt.month
        self.demographic_df['quarter'] = self.demographic_df['date'].dt.quarter
        self.demographic_df['day_of_week'] = self.demographic_df['date'].dt.dayofweek
        
        # Biometric data features
        self.biometric_df['total_bio_updates'] = (
            self.biometric_df['bio_age_5_17'] + 
            self.biometric_df['bio_age_17_']
        )
        self.biometric_df['youth_bio_percentage'] = (
            self.biometric_df['bio_age_5_17'] / self.biometric_df['total_bio_updates'] * 100
        )
        self.biometric_df['adult_bio_percentage'] = (
            self.biometric_df['bio_age_17_'] / self.biometric_df['total_bio_updates'] * 100
        )
        
        # Add temporal features
        self.biometric_df['year'] = self.biometric_df['date'].dt.year
        self.biometric_df['month'] = self.biometric_df['date'].dt.month
        self.biometric_df['quarter'] = self.biometric_df['date'].dt.quarter
        self.biometric_df['day_of_week'] = self.biometric_df['date'].dt.dayofweek
        
        logger.info("✅ Derived features created successfully")
    
    def save_processed_data(self):
        """Save cleaned and processed datasets"""
        try:
            self.enrolment_df.to_csv(self.processed_path / "real_enrolment_processed.csv", index=False)
            self.demographic_df.to_csv(self.processed_path / "real_demographic_processed.csv", index=False)
            self.biometric_df.to_csv(self.processed_path / "real_biometric_processed.csv", index=False)
            
            logger.info("✅ Real processed data saved successfully")
            
        except Exception as e:
            logger.error(f"❌ Error saving processed data: {e}")
    
    def get_data_summary(self):
        """Generate comprehensive summary of real datasets"""
        summary = {
            'enrolment': {
                'shape': self.enrolment_df.shape,
                'total_records': len(self.enrolment_df),
                'date_range': f"{self.enrolment_df['date'].min()} to {self.enrolment_df['date'].max()}",
                'states': self.enrolment_df['state'].nunique(),
                'districts': self.enrolment_df['district'].nunique(),
                'total_enrolments': self.enrolment_df['total_enrolments'].sum(),
                'avg_daily_enrolments': self.enrolment_df['total_enrolments'].mean(),
                'columns': list(self.enrolment_df.columns)
            },
            'demographic': {
                'shape': self.demographic_df.shape,
                'total_records': len(self.demographic_df),
                'date_range': f"{self.demographic_df['date'].min()} to {self.demographic_df['date'].max()}",
                'states': self.demographic_df['state'].nunique(),
                'districts': self.demographic_df['district'].nunique(),
                'total_updates': self.demographic_df['total_updates'].sum(),
                'avg_daily_updates': self.demographic_df['total_updates'].mean(),
                'columns': list(self.demographic_df.columns)
            },
            'biometric': {
                'shape': self.biometric_df.shape,
                'total_records': len(self.biometric_df),
                'date_range': f"{self.biometric_df['date'].min()} to {self.biometric_df['date'].max()}",
                'states': self.biometric_df['state'].nunique(),
                'districts': self.biometric_df['district'].nunique(),
                'total_bio_updates': self.biometric_df['total_bio_updates'].sum(),
                'avg_daily_bio_updates': self.biometric_df['total_bio_updates'].mean(),
                'columns': list(self.biometric_df.columns)
            }
        }
        
        return summary
    
    def generate_insights(self):
        """Generate key insights from real UIDAI data"""
        insights = []
        
        # Top states by enrolment
        top_enrolment_states = self.enrolment_df.groupby('state')['total_enrolments'].sum().nlargest(5)
        insights.append(f"🏆 Top 5 states by total enrolments: {', '.join(top_enrolment_states.index.tolist())}")
        
        # Top states by demographic updates
        top_demo_states = self.demographic_df.groupby('state')['total_updates'].sum().nlargest(5)
        insights.append(f"📝 Top 5 states by demographic updates: {', '.join(top_demo_states.index.tolist())}")
        
        # Top states by biometric updates
        top_bio_states = self.biometric_df.groupby('state')['total_bio_updates'].sum().nlargest(5)
        insights.append(f"🔒 Top 5 states by biometric updates: {', '.join(top_bio_states.index.tolist())}")
        
        # Age group patterns
        avg_child_pct = self.enrolment_df['child_percentage'].mean()
        avg_youth_pct = self.enrolment_df['youth_percentage'].mean()
        avg_adult_pct = self.enrolment_df['adult_percentage'].mean()
        insights.append(f"👶 Age distribution in enrolments: Children {avg_child_pct:.1f}%, Youth {avg_youth_pct:.1f}%, Adults {avg_adult_pct:.1f}%")
        
        # Temporal patterns
        monthly_enrolments = self.enrolment_df.groupby('month')['total_enrolments'].sum()
        peak_month = monthly_enrolments.idxmax()
        month_names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        insights.append(f"📅 Peak enrolment month: {month_names[peak_month-1]} with {monthly_enrolments[peak_month]:,} total enrolments")
        
        # Update patterns
        total_enrolments = self.enrolment_df['total_enrolments'].sum()
        total_demo_updates = self.demographic_df['total_updates'].sum()
        total_bio_updates = self.biometric_df['total_bio_updates'].sum()
        
        insights.append(f"📊 Total activity: {total_enrolments:,} enrolments, {total_demo_updates:,} demographic updates, {total_bio_updates:,} biometric updates")
        
        # Geographic coverage
        total_states = self.enrolment_df['state'].nunique()
        total_districts = self.enrolment_df['district'].nunique()
        insights.append(f"🗺️ Geographic coverage: {total_states} states and {total_districts} districts")
        
        return insights

if __name__ == "__main__":
    processor = RealDataProcessor()
    
    if processor.load_real_data():
        processor.clean_real_data()
        processor.create_derived_features()
        processor.save_processed_data()
        
        summary = processor.get_data_summary()
        insights = processor.generate_insights()
        
        print("\nREAL UIDAI DATA PROCESSING COMPLETED!")
        print("=" * 50)
        
        print("\n📊 DATASET SUMMARY:")
        for dataset, info in summary.items():
            print(f"\n{dataset.upper()}:")
            print(f"  Records: {info['total_records']:,}")
            print(f"  Date Range: {info['date_range']}")
            print(f"  States: {info['states']}")
            print(f"  Districts: {info['districts']}")
        
        print("\n💡 KEY INSIGHTS:")
        for i, insight in enumerate(insights, 1):
            print(f"{i}. {insight}")
        
        print(f"\n✅ Processed data saved to: data/processed/")
        print("🚀 Ready for advanced analysis with real UIDAI data!")