"""
Data processing utilities for UIDAI Hackathon 2026
"""

import pandas as pd
import numpy as np
from pathlib import Path
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DataProcessor:
    """Main class for processing UIDAI datasets"""
    
    def __init__(self, data_path: str = "data/raw"):
        self.data_path = Path(data_path)
        self.processed_path = Path("data/processed")
        self.processed_path.mkdir(parents=True, exist_ok=True)
        
    def load_raw_data(self):
        """Load raw datasets from UIDAI"""
        try:
            self.enrolment_df = pd.read_csv(self.data_path / "enrolment_data.csv")
            self.demographic_df = pd.read_csv(self.data_path / "demographic_update_data.csv")
            self.biometric_df = pd.read_csv(self.data_path / "biometric_update_data.csv")
            
            # Convert date columns
            self.enrolment_df['enrolment_date'] = pd.to_datetime(self.enrolment_df['enrolment_date'])
            self.demographic_df['update_date'] = pd.to_datetime(self.demographic_df['update_date'])
            self.biometric_df['update_date'] = pd.to_datetime(self.biometric_df['update_date'])
            
            logger.info("Raw data loaded successfully")
            logger.info(f"Enrolment data shape: {self.enrolment_df.shape}")
            logger.info(f"Demographic data shape: {self.demographic_df.shape}")
            logger.info(f"Biometric data shape: {self.biometric_df.shape}")
            return True
            
        except FileNotFoundError as e:
            logger.error(f"Data files not found: {e}")
            return False
    
    def clean_data(self):
        """Clean and preprocess the datasets"""
        logger.info("Starting data cleaning...")
        
        # Clean enrolment data
        self.enrolment_df = self._clean_enrolment_data(self.enrolment_df)
        
        # Clean demographic data
        self.demographic_df = self._clean_demographic_data(self.demographic_df)
        
        # Clean biometric data
        self.biometric_df = self._clean_biometric_data(self.biometric_df)
        
        logger.info("Data cleaning completed")
    
    def _clean_enrolment_data(self, df):
        """Clean enrolment dataset"""
        # Remove duplicates
        df = df.drop_duplicates()
        
        # Handle missing values
        df['quality_score'] = df['quality_score'].fillna(df['quality_score'].median())
        df['processing_time_days'] = df['processing_time_days'].fillna(df['processing_time_days'].median())
        
        # Cap outliers
        df['quality_score'] = df['quality_score'].clip(0, 100)
        df['processing_time_days'] = df['processing_time_days'].clip(1, 30)
        
        return df
    
    def _clean_demographic_data(self, df):
        """Clean demographic update dataset"""
        # Remove duplicates
        df = df.drop_duplicates()
        
        # Handle missing values
        df['verification_score'] = df['verification_score'].fillna(df['verification_score'].median())
        df['processing_time_days'] = df['processing_time_days'].fillna(df['processing_time_days'].median())
        
        # Cap outliers
        df['verification_score'] = df['verification_score'].clip(0, 100)
        df['processing_time_days'] = df['processing_time_days'].clip(1, 30)
        df['documents_submitted'] = df['documents_submitted'].clip(1, 10)
        
        return df
    
    def _clean_biometric_data(self, df):
        """Clean biometric update dataset"""
        # Remove duplicates
        df = df.drop_duplicates()
        
        # Handle missing values
        df['success_rate'] = df['success_rate'].fillna(df['success_rate'].median())
        df['processing_time_minutes'] = df['processing_time_minutes'].fillna(df['processing_time_minutes'].median())
        
        # Cap outliers
        df['success_rate'] = df['success_rate'].clip(0, 100)
        df['processing_time_minutes'] = df['processing_time_minutes'].clip(5, 120)
        df['attempts_required'] = df['attempts_required'].clip(1, 5)
        
        return df
    
    def create_derived_features(self):
        """Create new features for analysis"""
        logger.info("Creating derived features...")
        
        # Enrolment data features
        self.enrolment_df['age_numeric'] = self.enrolment_df['age_group'].map({
            '0-10': 5, '11-20': 15, '21-30': 25, '31-40': 35, 
            '41-50': 45, '51-60': 55, '60+': 65
        })
        self.enrolment_df['is_rural'] = (self.enrolment_df['urban_rural'] == 'Rural').astype(int)
        self.enrolment_df['processing_efficiency'] = self.enrolment_df['quality_score'] / self.enrolment_df['processing_time_days']
        
        # Demographic data features
        self.demographic_df['age_numeric'] = self.demographic_df['age_group'].map({
            '0-10': 5, '11-20': 15, '21-30': 25, '31-40': 35, 
            '41-50': 45, '51-60': 55, '60+': 65
        })
        self.demographic_df['is_multiple_update'] = (self.demographic_df['update_type'] == 'Multiple').astype(int)
        self.demographic_df['update_efficiency'] = self.demographic_df['verification_score'] / self.demographic_df['processing_time_days']
        
        # Biometric data features
        self.biometric_df['age_numeric'] = self.biometric_df['age_group'].map({
            '0-10': 5, '11-20': 15, '21-30': 25, '31-40': 35, 
            '41-50': 45, '51-60': 55, '60+': 65
        })
        self.biometric_df['is_multiple_biometric'] = (self.biometric_df['biometric_type'] == 'Multiple').astype(int)
        self.biometric_df['efficiency_score'] = self.biometric_df['success_rate'] / self.biometric_df['processing_time_minutes']
        
        logger.info("Derived features created successfully")
    
    def save_processed_data(self):
        """Save cleaned and processed datasets"""
        try:
            self.enrolment_df.to_csv(self.processed_path / "enrolment_processed.csv", index=False)
            self.demographic_df.to_csv(self.processed_path / "demographic_processed.csv", index=False)
            self.biometric_df.to_csv(self.processed_path / "biometric_processed.csv", index=False)
            
            logger.info("Processed data saved successfully")
            
        except Exception as e:
            logger.error(f"Error saving processed data: {e}")
    
    def get_data_summary(self):
        """Generate summary statistics for all datasets"""
        summary = {}
        
        for name, df in [("enrolment", self.enrolment_df), 
                        ("demographic", self.demographic_df),
                        ("biometric", self.biometric_df)]:
            summary[name] = {
                "shape": df.shape,
                "columns": list(df.columns),
                "missing_values": df.isnull().sum().to_dict(),
                "data_types": df.dtypes.to_dict()
            }
        
        return summary

if __name__ == "__main__":
    processor = DataProcessor()
    
    if processor.load_raw_data():
        processor.clean_data()
        processor.create_derived_features()
        processor.save_processed_data()
        
        summary = processor.get_data_summary()
        print("Data processing completed!")
        print(f"Summary: {summary}")