"""
Database Manager for UIDAI Data Hackathon 2026
Comprehensive database system to store all datasets, results, and insights
"""

import sqlite3
import pandas as pd
import numpy as np
import json
import logging
from pathlib import Path
from datetime import datetime
import pickle
import base64

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class UidaiDatabaseManager:
    """Comprehensive database manager for UIDAI hackathon project"""
    
    def __init__(self, db_path: str = "database/uidai_hackathon.db"):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = None
        self.setup_database()
        
    def setup_database(self):
        """Initialize database with all required tables"""
        logger.info("🗄️ Setting up UIDAI Hackathon Database...")
        
        self.conn = sqlite3.connect(str(self.db_path))
        self.conn.execute("PRAGMA foreign_keys = ON")
        
        # Create all tables
        self.create_raw_data_tables()
        self.create_processed_data_tables()
        self.create_analysis_results_tables()
        self.create_insights_tables()
        self.create_visualizations_table()
        self.create_metadata_tables()
        
        logger.info("✅ Database setup completed!")
    
    def create_raw_data_tables(self):
        """Create tables for raw UIDAI datasets"""
        
        # Raw Enrolment Data
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS raw_enrolment (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date DATE NOT NULL,
                state TEXT NOT NULL,
                district TEXT NOT NULL,
                pincode TEXT,
                age_0_5 INTEGER DEFAULT 0,
                age_5_17 INTEGER DEFAULT 0,
                age_18_greater INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_raw_enrolment_date ON raw_enrolment(date)")
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_raw_enrolment_state ON raw_enrolment(state)")
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_raw_enrolment_district ON raw_enrolment(district)")
        
        # Raw Demographic Updates
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS raw_demographic (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date DATE NOT NULL,
                state TEXT NOT NULL,
                district TEXT NOT NULL,
                pincode TEXT,
                demo_age_5_17 INTEGER DEFAULT 0,
                demo_age_17_ INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_raw_demographic_date ON raw_demographic(date)")
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_raw_demographic_state ON raw_demographic(state)")
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_raw_demographic_district ON raw_demographic(district)")
        
        # Raw Biometric Updates
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS raw_biometric (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date DATE NOT NULL,
                state TEXT NOT NULL,
                district TEXT NOT NULL,
                pincode TEXT,
                bio_age_5_17 INTEGER DEFAULT 0,
                bio_age_17_ INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_raw_biometric_date ON raw_biometric(date)")
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_raw_biometric_state ON raw_biometric(state)")
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_raw_biometric_district ON raw_biometric(district)")
        
        logger.info("✅ Raw data tables created")
    
    def create_processed_data_tables(self):
        """Create tables for processed and cleaned data"""
        
        # Processed Enrolment Data
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS processed_enrolment (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date DATE NOT NULL,
                state TEXT NOT NULL,
                district TEXT NOT NULL,
                pincode TEXT,
                age_0_5 INTEGER DEFAULT 0,
                age_5_17 INTEGER DEFAULT 0,
                age_18_greater INTEGER DEFAULT 0,
                total_enrolments INTEGER DEFAULT 0,
                child_percentage REAL DEFAULT 0,
                youth_percentage REAL DEFAULT 0,
                adult_percentage REAL DEFAULT 0,
                year INTEGER,
                month INTEGER,
                quarter INTEGER,
                day_of_week INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_processed_enrolment_date ON processed_enrolment(date)")
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_processed_enrolment_state ON processed_enrolment(state)")
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_processed_enrolment_total ON processed_enrolment(total_enrolments)")
        
        # Processed Demographic Data
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS processed_demographic (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date DATE NOT NULL,
                state TEXT NOT NULL,
                district TEXT NOT NULL,
                pincode TEXT,
                demo_age_5_17 INTEGER DEFAULT 0,
                demo_age_17_ INTEGER DEFAULT 0,
                total_updates INTEGER DEFAULT 0,
                youth_update_percentage REAL DEFAULT 0,
                adult_update_percentage REAL DEFAULT 0,
                year INTEGER,
                month INTEGER,
                quarter INTEGER,
                day_of_week INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_processed_demographic_date ON processed_demographic(date)")
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_processed_demographic_state ON processed_demographic(state)")
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_processed_demographic_total ON processed_demographic(total_updates)")
        
        # Processed Biometric Data
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS processed_biometric (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date DATE NOT NULL,
                state TEXT NOT NULL,
                district TEXT NOT NULL,
                pincode TEXT,
                bio_age_5_17 INTEGER DEFAULT 0,
                bio_age_17_ INTEGER DEFAULT 0,
                total_bio_updates INTEGER DEFAULT 0,
                youth_bio_percentage REAL DEFAULT 0,
                adult_bio_percentage REAL DEFAULT 0,
                year INTEGER,
                month INTEGER,
                quarter INTEGER,
                day_of_week INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_processed_biometric_date ON processed_biometric(date)")
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_processed_biometric_state ON processed_biometric(state)")
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_processed_biometric_total ON processed_biometric(total_bio_updates)")
        
        logger.info("✅ Processed data tables created")
    
    def create_analysis_results_tables(self):
        """Create tables for analysis results"""
        
        # Statistical Analysis Results
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS statistical_analysis (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                analysis_type TEXT NOT NULL,
                dataset_name TEXT NOT NULL,
                column_name TEXT,
                statistic_name TEXT NOT NULL,
                statistic_value REAL,
                p_value REAL,
                confidence_interval_lower REAL,
                confidence_interval_upper REAL,
                sample_size INTEGER,
                analysis_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_statistical_analysis_type ON statistical_analysis(analysis_type)")
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_statistical_dataset ON statistical_analysis(dataset_name)")
        
        # Correlation Analysis
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS correlation_analysis (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                dataset_name TEXT NOT NULL,
                variable1 TEXT NOT NULL,
                variable2 TEXT NOT NULL,
                correlation_coefficient REAL NOT NULL,
                correlation_strength TEXT,
                p_value REAL,
                sample_size INTEGER,
                analysis_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_correlation_dataset ON correlation_analysis(dataset_name)")
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_correlation_coefficient ON correlation_analysis(correlation_coefficient)")
        
        # Geographic Analysis
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS geographic_analysis (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                state TEXT NOT NULL,
                district TEXT,
                metric_name TEXT NOT NULL,
                metric_value REAL NOT NULL,
                rank_position INTEGER,
                percentage_of_total REAL,
                analysis_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_geographic_state ON geographic_analysis(state)")
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_geographic_metric ON geographic_analysis(metric_name)")
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_geographic_rank ON geographic_analysis(rank_position)")
        
        # Temporal Analysis
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS temporal_analysis (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                time_period TEXT NOT NULL,
                time_value TEXT NOT NULL,
                metric_name TEXT NOT NULL,
                metric_value REAL NOT NULL,
                trend_direction TEXT,
                seasonal_pattern TEXT,
                analysis_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_temporal_period ON temporal_analysis(time_period)")
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_temporal_metric ON temporal_analysis(metric_name)")
        
        logger.info("✅ Analysis results tables created")
    
    def create_insights_tables(self):
        """Create tables for insights and findings"""
        
        # Key Insights
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS key_insights (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                insight_category TEXT NOT NULL,
                insight_title TEXT NOT NULL,
                insight_description TEXT NOT NULL,
                supporting_data TEXT,
                confidence_level TEXT,
                business_impact TEXT,
                recommendation TEXT,
                priority_level INTEGER DEFAULT 3,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_insights_category ON key_insights(insight_category)")
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_insights_priority ON key_insights(priority_level)")
        
        # Anomalies and Outliers
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS anomalies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                dataset_name TEXT NOT NULL,
                anomaly_type TEXT NOT NULL,
                location_state TEXT,
                location_district TEXT,
                date_detected DATE,
                anomaly_value REAL,
                expected_value REAL,
                deviation_percentage REAL,
                severity_level TEXT,
                description TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_anomalies_dataset ON anomalies(dataset_name)")
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_anomalies_type ON anomalies(anomaly_type)")
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_anomalies_severity ON anomalies(severity_level)")
        
        # Predictive Indicators
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS predictive_indicators (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                indicator_name TEXT NOT NULL,
                indicator_type TEXT NOT NULL,
                current_value REAL NOT NULL,
                predicted_value REAL,
                prediction_confidence REAL,
                time_horizon TEXT,
                methodology TEXT,
                business_relevance TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_predictive_name ON predictive_indicators(indicator_name)")
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_predictive_type ON predictive_indicators(indicator_type)")
        
        logger.info("✅ Insights tables created")
    
    def create_visualizations_table(self):
        """Create table for visualization metadata"""
        
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS visualizations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                visualization_name TEXT NOT NULL,
                visualization_type TEXT NOT NULL,
                file_path TEXT NOT NULL,
                title TEXT,
                description TEXT,
                data_sources TEXT,
                key_findings TEXT,
                file_size_bytes INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_visualizations_type ON visualizations(visualization_type)")
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_visualizations_name ON visualizations(visualization_name)")
        
        logger.info("✅ Visualizations table created")
    
    def create_metadata_tables(self):
        """Create metadata and system tables"""
        
        # Data Processing Log
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS processing_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                process_name TEXT NOT NULL,
                process_type TEXT NOT NULL,
                status TEXT NOT NULL,
                records_processed INTEGER DEFAULT 0,
                records_cleaned INTEGER DEFAULT 0,
                duplicates_removed INTEGER DEFAULT 0,
                errors_encountered INTEGER DEFAULT 0,
                processing_time_seconds REAL,
                start_time TIMESTAMP,
                end_time TIMESTAMP,
                details TEXT
            )
        """)
        
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_processing_name ON processing_log(process_name)")
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_processing_status ON processing_log(status)")
        
        # System Performance
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS system_performance (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                operation_name TEXT NOT NULL,
                execution_time_seconds REAL NOT NULL,
                memory_usage_mb REAL,
                cpu_usage_percent REAL,
                records_per_second REAL,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_performance_operation ON system_performance(operation_name)")
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_performance_timestamp ON system_performance(timestamp)")
        
        # Project Metadata
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS project_metadata (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                key_name TEXT UNIQUE NOT NULL,
                key_value TEXT NOT NULL,
                description TEXT,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Initialize project metadata
        metadata = [
            ('project_name', 'UIDAI Data Hackathon 2026', 'Project name'),
            ('total_records', '4347383', 'Total records processed'),
            ('database_version', '1.0', 'Database schema version'),
            ('last_analysis_date', datetime.now().isoformat(), 'Last analysis execution'),
            ('enrolment_records', '983072', 'Total enrolment records'),
            ('demographic_records', '1598099', 'Total demographic records'),
            ('biometric_records', '1766212', 'Total biometric records')
        ]
        
        for key, value, desc in metadata:
            self.conn.execute("""
                INSERT OR REPLACE INTO project_metadata (key_name, key_value, description)
                VALUES (?, ?, ?)
            """, (key, value, desc))
        
        self.conn.commit()
        logger.info("✅ Metadata tables created and initialized")
    
    def store_raw_data(self, dataset_type: str, df: pd.DataFrame):
        """Store raw dataset in database"""
        logger.info(f"📥 Storing raw {dataset_type} data ({len(df):,} records)...")
        
        table_name = f"raw_{dataset_type}"
        df.to_sql(table_name, self.conn, if_exists='replace', index=False)
        
        # Log the operation
        self.log_processing_operation(
            f"store_raw_{dataset_type}",
            "data_storage",
            "completed",
            len(df)
        )
        
        logger.info(f"✅ Raw {dataset_type} data stored successfully")
    
    def store_processed_data(self, dataset_type: str, df: pd.DataFrame):
        """Store processed dataset in database"""
        logger.info(f"📥 Storing processed {dataset_type} data ({len(df):,} records)...")
        
        table_name = f"processed_{dataset_type}"
        df.to_sql(table_name, self.conn, if_exists='replace', index=False)
        
        # Log the operation
        self.log_processing_operation(
            f"store_processed_{dataset_type}",
            "data_storage",
            "completed",
            len(df)
        )
        
        logger.info(f"✅ Processed {dataset_type} data stored successfully")
    
    def store_statistical_analysis(self, analysis_results: dict):
        """Store statistical analysis results"""
        logger.info("📊 Storing statistical analysis results...")
        
        for analysis_type, results in analysis_results.items():
            if isinstance(results, dict):
                for key, value in results.items():
                    if isinstance(value, (int, float)):
                        self.conn.execute("""
                            INSERT INTO statistical_analysis 
                            (analysis_type, dataset_name, statistic_name, statistic_value)
                            VALUES (?, ?, ?, ?)
                        """, (analysis_type, 'combined', key, float(value)))
        
        self.conn.commit()
        logger.info("✅ Statistical analysis results stored")
    
    def store_geographic_analysis(self, geo_results: dict):
        """Store geographic analysis results"""
        logger.info("🗺️ Storing geographic analysis results...")
        
        for metric_name, state_data in geo_results.items():
            if isinstance(state_data, pd.Series):
                for rank, (state, value) in enumerate(state_data.items(), 1):
                    self.conn.execute("""
                        INSERT INTO geographic_analysis 
                        (state, metric_name, metric_value, rank_position)
                        VALUES (?, ?, ?, ?)
                    """, (state, metric_name, float(value), rank))
        
        self.conn.commit()
        logger.info("✅ Geographic analysis results stored")
    
    def store_insights(self, insights: list, category: str = "general"):
        """Store key insights"""
        logger.info(f"💡 Storing {len(insights)} insights...")
        
        for insight in insights:
            # Extract priority from insight text (if contains priority indicators)
            priority = 3  # default
            if any(word in insight.lower() for word in ['critical', 'urgent', 'top']):
                priority = 1
            elif any(word in insight.lower() for word in ['important', 'significant']):
                priority = 2
            
            self.conn.execute("""
                INSERT INTO key_insights 
                (insight_category, insight_title, insight_description, priority_level)
                VALUES (?, ?, ?, ?)
            """, (category, insight[:100], insight, priority))
        
        self.conn.commit()
        logger.info("✅ Insights stored successfully")
    
    def store_visualization_metadata(self, viz_name: str, viz_type: str, file_path: str, 
                                   title: str = "", description: str = ""):
        """Store visualization metadata"""
        
        file_size = 0
        if Path(file_path).exists():
            file_size = Path(file_path).stat().st_size
        
        self.conn.execute("""
            INSERT INTO visualizations 
            (visualization_name, visualization_type, file_path, title, description, file_size_bytes)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (viz_name, viz_type, file_path, title, description, file_size))
        
        self.conn.commit()
    
    def log_processing_operation(self, process_name: str, process_type: str, status: str, 
                               records_processed: int = 0, processing_time: float = 0):
        """Log processing operations"""
        
        self.conn.execute("""
            INSERT INTO processing_log 
            (process_name, process_type, status, records_processed, processing_time_seconds, start_time)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (process_name, process_type, status, records_processed, processing_time, datetime.now()))
        
        self.conn.commit()
    
    def get_database_summary(self):
        """Get comprehensive database summary"""
        summary = {}
        
        # Get table sizes
        tables = [
            'raw_enrolment', 'raw_demographic', 'raw_biometric',
            'processed_enrolment', 'processed_demographic', 'processed_biometric',
            'statistical_analysis', 'geographic_analysis', 'temporal_analysis',
            'key_insights', 'anomalies', 'visualizations'
        ]
        
        for table in tables:
            try:
                cursor = self.conn.execute(f"SELECT COUNT(*) FROM {table}")
                count = cursor.fetchone()[0]
                summary[table] = count
            except sqlite3.OperationalError:
                summary[table] = 0
        
        # Get database file size
        db_size_mb = self.db_path.stat().st_size / (1024 * 1024) if self.db_path.exists() else 0
        summary['database_size_mb'] = round(db_size_mb, 2)
        
        return summary
    
    def export_insights_report(self, output_path: str = "database/insights_report.json"):
        """Export comprehensive insights report"""
        logger.info("📋 Generating comprehensive insights report...")
        
        report = {
            'database_summary': self.get_database_summary(),
            'key_insights': [],
            'top_states': [],
            'temporal_patterns': [],
            'statistical_summary': []
        }
        
        # Get key insights
        cursor = self.conn.execute("""
            SELECT insight_category, insight_title, insight_description, priority_level
            FROM key_insights ORDER BY priority_level, created_at DESC
        """)
        
        for row in cursor.fetchall():
            report['key_insights'].append({
                'category': row[0],
                'title': row[1],
                'description': row[2],
                'priority': row[3]
            })
        
        # Get top states
        cursor = self.conn.execute("""
            SELECT state, metric_name, metric_value, rank_position
            FROM geographic_analysis 
            WHERE rank_position <= 5
            ORDER BY metric_name, rank_position
        """)
        
        for row in cursor.fetchall():
            report['top_states'].append({
                'state': row[0],
                'metric': row[1],
                'value': row[2],
                'rank': row[3]
            })
        
        # Save report
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'w') as f:
            json.dump(report, f, indent=2, default=str)
        
        logger.info(f"✅ Insights report exported to {output_path}")
        return report
    
    def create_database_backup(self, backup_path: str = None):
        """Create database backup"""
        if backup_path is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_path = f"database/backup_uidai_hackathon_{timestamp}.db"
        
        backup_path = Path(backup_path)
        backup_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Create backup
        backup_conn = sqlite3.connect(str(backup_path))
        self.conn.backup(backup_conn)
        backup_conn.close()
        
        logger.info(f"✅ Database backup created: {backup_path}")
        return backup_path
    
    def close(self):
        """Close database connection"""
        if self.conn:
            self.conn.close()
            logger.info("🗄️ Database connection closed")

def main():
    """Demonstrate database functionality"""
    print("🗄️ UIDAI Database Manager Demo")
    print("=" * 50)
    
    # Initialize database
    db = UidaiDatabaseManager()
    
    # Get summary
    summary = db.get_database_summary()
    print("\n📊 Database Summary:")
    for table, count in summary.items():
        if table != 'database_size_mb':
            print(f"  {table}: {count:,} records")
    print(f"  Database size: {summary['database_size_mb']} MB")
    
    # Create backup
    backup_path = db.create_database_backup()
    print(f"\n💾 Backup created: {backup_path}")
    
    # Export insights
    report = db.export_insights_report()
    print(f"\n📋 Insights report generated with {len(report['key_insights'])} insights")
    
    db.close()
    print("\n✅ Database demo completed!")

if __name__ == "__main__":
    main()