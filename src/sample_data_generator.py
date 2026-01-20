"""
Sample data generator for UIDAI Hackathon 2026
Creates realistic sample datasets for development and testing
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
from pathlib import Path

class SampleDataGenerator:
    """Generate realistic sample data mimicking UIDAI datasets"""
    
    def __init__(self, seed=42):
        np.random.seed(seed)
        random.seed(seed)
        
        # Indian states for realistic geographic data
        self.states = [
            'Andhra Pradesh', 'Arunachal Pradesh', 'Assam', 'Bihar', 'Chhattisgarh',
            'Goa', 'Gujarat', 'Haryana', 'Himachal Pradesh', 'Jharkhand', 'Karnataka',
            'Kerala', 'Madhya Pradesh', 'Maharashtra', 'Manipur', 'Meghalaya', 'Mizoram',
            'Nagaland', 'Odisha', 'Punjab', 'Rajasthan', 'Sikkim', 'Tamil Nadu',
            'Telangana', 'Tripura', 'Uttar Pradesh', 'Uttarakhand', 'West Bengal'
        ]
        
        # Age groups with realistic distributions
        self.age_groups = ['0-10', '11-20', '21-30', '31-40', '41-50', '51-60', '60+']
        self.age_weights = [0.15, 0.18, 0.20, 0.18, 0.15, 0.10, 0.04]
        
        # Gender distribution
        self.genders = ['Male', 'Female', 'Other']
        self.gender_weights = [0.52, 0.47, 0.01]
        
    def generate_enrolment_data(self, n_records=100000):
        """Generate sample enrolment data"""
        
        # Generate date range (2010-2025)
        start_date = datetime(2010, 1, 1)
        end_date = datetime(2025, 12, 31)
        date_range = (end_date - start_date).days
        
        data = {
            'enrolment_id': [f'ENR{str(i).zfill(8)}' for i in range(1, n_records + 1)],
            'enrolment_date': [start_date + timedelta(days=random.randint(0, date_range)) for _ in range(n_records)],
            'state': np.random.choice(self.states, n_records, p=self._get_state_weights()),
            'district': [f'District_{random.randint(1, 50)}' for _ in range(n_records)],
            'age_group': np.random.choice(self.age_groups, n_records, p=self.age_weights),
            'gender': np.random.choice(self.genders, n_records, p=self.gender_weights),
            'urban_rural': np.random.choice(['Urban', 'Rural'], n_records, p=[0.35, 0.65]),
            'enrolment_type': np.random.choice(['New', 'Correction'], n_records, p=[0.85, 0.15]),
            'enrolment_center_type': np.random.choice(['Permanent', 'Mobile', 'Camp'], n_records, p=[0.60, 0.25, 0.15]),
            'processing_time_days': np.random.exponential(3, n_records).astype(int) + 1,
            'quality_score': np.random.normal(85, 10, n_records).clip(0, 100)
        }
        
        df = pd.DataFrame(data)
        
        # Add seasonal patterns
        df['month'] = df['enrolment_date'].dt.month
        df['year'] = df['enrolment_date'].dt.year
        df['quarter'] = df['enrolment_date'].dt.quarter
        
        # Add some realistic correlations
        # Rural areas tend to have more mobile/camp centers
        rural_mask = df['urban_rural'] == 'Rural'
        df.loc[rural_mask, 'enrolment_center_type'] = np.random.choice(
            ['Permanent', 'Mobile', 'Camp'], 
            rural_mask.sum(), 
            p=[0.40, 0.35, 0.25]
        )
        
        return df
    
    def generate_demographic_update_data(self, n_records=50000):
        """Generate sample demographic update data"""
        
        start_date = datetime(2015, 1, 1)
        end_date = datetime(2025, 12, 31)
        date_range = (end_date - start_date).days
        
        data = {
            'update_id': [f'DEM{str(i).zfill(8)}' for i in range(1, n_records + 1)],
            'update_date': [start_date + timedelta(days=random.randint(0, date_range)) for _ in range(n_records)],
            'state': np.random.choice(self.states, n_records, p=self._get_state_weights()),
            'age_group': np.random.choice(self.age_groups, n_records, p=self.age_weights),
            'gender': np.random.choice(self.genders, n_records, p=self.gender_weights),
            'update_type': np.random.choice([
                'Name', 'Address', 'Phone', 'Email', 'Photo', 'Multiple'
            ], n_records, p=[0.25, 0.35, 0.15, 0.10, 0.10, 0.05]),
            'update_reason': np.random.choice([
                'Marriage', 'Migration', 'Correction', 'Document_Update', 'Other'
            ], n_records, p=[0.20, 0.25, 0.30, 0.15, 0.10]),
            'processing_status': np.random.choice([
                'Completed', 'Pending', 'Rejected'
            ], n_records, p=[0.80, 0.15, 0.05]),
            'processing_time_days': np.random.exponential(5, n_records).astype(int) + 1,
            'documents_submitted': np.random.randint(1, 6, n_records),
            'verification_score': np.random.normal(75, 15, n_records).clip(0, 100)
        }
        
        df = pd.DataFrame(data)
        
        # Add temporal features
        df['month'] = df['update_date'].dt.month
        df['year'] = df['update_date'].dt.year
        df['quarter'] = df['update_date'].dt.quarter
        df['day_of_week'] = df['update_date'].dt.dayofweek
        
        # Add realistic patterns
        # Marriage updates more common for 21-40 age group
        marriage_mask = df['update_reason'] == 'Marriage'
        df.loc[marriage_mask, 'age_group'] = np.random.choice(
            ['21-30', '31-40'], 
            marriage_mask.sum(), 
            p=[0.70, 0.30]
        )
        
        return df
    
    def generate_biometric_update_data(self, n_records=30000):
        """Generate sample biometric update data"""
        
        start_date = datetime(2018, 1, 1)
        end_date = datetime(2025, 12, 31)
        date_range = (end_date - start_date).days
        
        data = {
            'update_id': [f'BIO{str(i).zfill(8)}' for i in range(1, n_records + 1)],
            'update_date': [start_date + timedelta(days=random.randint(0, date_range)) for _ in range(n_records)],
            'state': np.random.choice(self.states, n_records, p=self._get_state_weights()),
            'age_group': np.random.choice(self.age_groups, n_records, p=self.age_weights),
            'gender': np.random.choice(self.genders, n_records, p=self.gender_weights),
            'biometric_type': np.random.choice([
                'Fingerprint', 'Iris', 'Photo', 'Multiple'
            ], n_records, p=[0.45, 0.25, 0.20, 0.10]),
            'update_reason': np.random.choice([
                'Poor_Quality', 'Damage', 'Age_Related', 'Medical', 'Other'
            ], n_records, p=[0.40, 0.20, 0.15, 0.15, 0.10]),
            'success_rate': np.random.normal(85, 12, n_records).clip(0, 100),
            'attempts_required': np.random.choice([1, 2, 3, 4, 5], n_records, p=[0.60, 0.25, 0.10, 0.03, 0.02]),
            'processing_time_minutes': np.random.exponential(15, n_records).astype(int) + 5,
            'quality_improvement': np.random.normal(20, 10, n_records).clip(-10, 50),
            'device_type': np.random.choice(['Standard', 'Advanced', 'Mobile'], n_records, p=[0.50, 0.35, 0.15])
        }
        
        df = pd.DataFrame(data)
        
        # Add temporal features
        df['month'] = df['update_date'].dt.month
        df['year'] = df['update_date'].dt.year
        df['quarter'] = df['update_date'].dt.quarter
        
        # Add realistic correlations
        # Older age groups more likely to have age-related updates
        age_related_mask = df['update_reason'] == 'Age_Related'
        df.loc[age_related_mask, 'age_group'] = np.random.choice(
            ['51-60', '60+'], 
            age_related_mask.sum(), 
            p=[0.60, 0.40]
        )
        
        return df
    
    def _get_state_weights(self):
        """Get realistic state population weights"""
        # Simplified weights based on population
        weights = np.random.dirichlet(np.ones(len(self.states)) * 2)
        # Make some states more prominent (UP, Maharashtra, etc.)
        weights[self.states.index('Uttar Pradesh')] *= 3
        weights[self.states.index('Maharashtra')] *= 2.5
        weights[self.states.index('Bihar')] *= 2
        weights[self.states.index('West Bengal')] *= 2
        weights[self.states.index('Madhya Pradesh')] *= 1.8
        
        # Normalize
        return weights / weights.sum()
    
    def generate_all_datasets(self, save_path="data/raw"):
        """Generate all sample datasets and save them"""
        save_path = Path(save_path)
        save_path.mkdir(parents=True, exist_ok=True)
        
        print("Generating sample datasets...")
        
        # Generate datasets
        enrolment_df = self.generate_enrolment_data(100000)
        demographic_df = self.generate_demographic_update_data(50000)
        biometric_df = self.generate_biometric_update_data(30000)
        
        # Save datasets
        enrolment_df.to_csv(save_path / "enrolment_data.csv", index=False)
        demographic_df.to_csv(save_path / "demographic_update_data.csv", index=False)
        biometric_df.to_csv(save_path / "biometric_update_data.csv", index=False)
        
        print(f"✅ Sample datasets generated and saved to {save_path}")
        print(f"📊 Enrolment records: {len(enrolment_df):,}")
        print(f"📊 Demographic updates: {len(demographic_df):,}")
        print(f"📊 Biometric updates: {len(biometric_df):,}")
        
        return enrolment_df, demographic_df, biometric_df

if __name__ == "__main__":
    generator = SampleDataGenerator()
    generator.generate_all_datasets()