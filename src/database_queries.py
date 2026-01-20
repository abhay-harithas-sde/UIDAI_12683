"""
Database Query Interface for UIDAI Data Hackathon 2026
Easy-to-use interface for querying the UIDAI database
"""

import sqlite3
import pandas as pd
import numpy as np
from pathlib import Path
from database_manager import UidaiDatabaseManager
import matplotlib.pyplot as plt
import seaborn as sns

class UidaiDatabaseQueries:
    """Easy query interface for UIDAI database"""
    
    def __init__(self, db_path: str = "database/uidai_hackathon.db"):
        self.db_path = Path(db_path)
        if not self.db_path.exists():
            raise FileNotFoundError(f"Database not found: {db_path}")
        
        self.conn = sqlite3.connect(str(self.db_path))
        
    def get_top_states_by_enrolments(self, limit: int = 10):
        """Get top states by total enrolments"""
        query = """
            SELECT state, SUM(total_enrolments) as total_enrolments,
                   COUNT(DISTINCT district) as districts_covered,
                   AVG(total_enrolments) as avg_daily_enrolments
            FROM processed_enrolment 
            GROUP BY state 
            ORDER BY total_enrolments DESC 
            LIMIT ?
        """
        return pd.read_sql_query(query, self.conn, params=[limit])
    
    def get_monthly_trends(self, dataset: str = 'enrolment'):
        """Get monthly trends for specified dataset"""
        
        if dataset == 'enrolment':
            query = """
                SELECT month, 
                       SUM(total_enrolments) as total_activity,
                       AVG(total_enrolments) as avg_daily_activity,
                       COUNT(DISTINCT state) as states_active
                FROM processed_enrolment 
                GROUP BY month 
                ORDER BY month
            """
        elif dataset == 'demographic':
            query = """
                SELECT month, 
                       SUM(total_updates) as total_activity,
                       AVG(total_updates) as avg_daily_activity,
                       COUNT(DISTINCT state) as states_active
                FROM processed_demographic 
                GROUP BY month 
                ORDER BY month
            """
        elif dataset == 'biometric':
            query = """
                SELECT month, 
                       SUM(total_bio_updates) as total_activity,
                       AVG(total_bio_updates) as avg_daily_activity,
                       COUNT(DISTINCT state) as states_active
                FROM processed_biometric 
                GROUP BY month 
                ORDER BY month
            """
        
        return pd.read_sql_query(query, self.conn)
    
    def get_age_distribution_analysis(self):
        """Get comprehensive age distribution analysis"""
        query = """
            SELECT state,
                   AVG(child_percentage) as avg_child_percentage,
                   AVG(youth_percentage) as avg_youth_percentage,
                   AVG(adult_percentage) as avg_adult_percentage,
                   SUM(total_enrolments) as total_enrolments
            FROM processed_enrolment 
            GROUP BY state 
            HAVING total_enrolments > 1000
            ORDER BY total_enrolments DESC
        """
        return pd.read_sql_query(query, self.conn)
    
    def get_peak_activity_analysis(self):
        """Get peak activity analysis across all datasets"""
        queries = {
            'daily_peaks': """
                SELECT date, SUM(total_enrolments) as daily_total
                FROM processed_enrolment 
                GROUP BY date 
                ORDER BY daily_total DESC 
                LIMIT 10
            """,
            'monthly_peaks': """
                SELECT month, SUM(total_enrolments) as monthly_total
                FROM processed_enrolment 
                GROUP BY month 
                ORDER BY monthly_total DESC
            """,
            'state_peaks': """
                SELECT state, date, SUM(total_enrolments) as state_daily_total
                FROM processed_enrolment 
                GROUP BY state, date 
                ORDER BY state_daily_total DESC 
                LIMIT 20
            """
        }
        
        results = {}
        for key, query in queries.items():
            results[key] = pd.read_sql_query(query, self.conn)
        
        return results
    
    def get_geographic_coverage_analysis(self):
        """Get geographic coverage analysis"""
        query = """
            SELECT state,
                   COUNT(DISTINCT district) as districts_covered,
                   COUNT(DISTINCT pincode) as pincodes_covered,
                   SUM(total_enrolments) as total_enrolments,
                   AVG(total_enrolments) as avg_enrolments_per_location
            FROM processed_enrolment 
            GROUP BY state 
            ORDER BY districts_covered DESC, total_enrolments DESC
        """
        return pd.read_sql_query(query, self.conn)
    
    def get_insights_by_category(self, category: str = None):
        """Get insights by category"""
        if category:
            query = """
                SELECT insight_category, insight_title, insight_description, 
                       priority_level, created_at
                FROM key_insights 
                WHERE insight_category = ?
                ORDER BY priority_level, created_at DESC
            """
            return pd.read_sql_query(query, self.conn, params=[category])
        else:
            query = """
                SELECT insight_category, insight_title, insight_description, 
                       priority_level, created_at
                FROM key_insights 
                ORDER BY priority_level, insight_category, created_at DESC
            """
            return pd.read_sql_query(query, self.conn)
    
    def get_statistical_summary(self):
        """Get comprehensive statistical summary"""
        query = """
            SELECT analysis_type, dataset_name, statistic_name, 
                   statistic_value, sample_size
            FROM statistical_analysis 
            ORDER BY analysis_type, dataset_name, statistic_name
        """
        return pd.read_sql_query(query, self.conn)
    
    def get_anomalies_report(self):
        """Get anomalies and outliers report"""
        query = """
            SELECT dataset_name, anomaly_type, location_state, 
                   date_detected, anomaly_value, expected_value,
                   deviation_percentage, severity_level, description
            FROM anomalies 
            ORDER BY severity_level, deviation_percentage DESC
        """
        return pd.read_sql_query(query, self.conn)
    
    def get_processing_performance(self):
        """Get processing performance metrics"""
        query = """
            SELECT process_name, process_type, status,
                   records_processed, processing_time_seconds,
                   ROUND(records_processed / processing_time_seconds, 2) as records_per_second
            FROM processing_log 
            WHERE status = 'completed'
            ORDER BY records_processed DESC
        """
        return pd.read_sql_query(query, self.conn)
    
    def get_visualization_inventory(self):
        """Get visualization inventory"""
        query = """
            SELECT visualization_name, visualization_type, title,
                   description, file_path, 
                   ROUND(file_size_bytes / 1024.0, 2) as file_size_kb,
                   created_at
            FROM visualizations 
            ORDER BY visualization_type, created_at DESC
        """
        return pd.read_sql_query(query, self.conn)
    
    def execute_custom_query(self, query: str, params: list = None):
        """Execute custom SQL query"""
        try:
            if params:
                return pd.read_sql_query(query, self.conn, params=params)
            else:
                return pd.read_sql_query(query, self.conn)
        except Exception as e:
            print(f"Query execution error: {e}")
            return None
    
    def get_database_schema(self):
        """Get database schema information"""
        query = """
            SELECT name, type, sql 
            FROM sqlite_master 
            WHERE type IN ('table', 'index')
            ORDER BY type, name
        """
        return pd.read_sql_query(query, self.conn)
    
    def generate_quick_report(self):
        """Generate quick database report"""
        print("📊 UIDAI DATABASE QUICK REPORT")
        print("=" * 50)
        
        # Database overview
        tables_query = """
            SELECT name, 
                   (SELECT COUNT(*) FROM sqlite_master WHERE type='table' AND name=m.name) as record_count
            FROM sqlite_master m 
            WHERE type='table' AND name NOT LIKE 'sqlite_%'
        """
        
        # Get record counts for each table
        table_counts = {}
        tables = ['raw_enrolment', 'raw_demographic', 'raw_biometric',
                 'processed_enrolment', 'processed_demographic', 'processed_biometric',
                 'key_insights', 'statistical_analysis', 'visualizations']
        
        for table in tables:
            try:
                count_query = f"SELECT COUNT(*) as count FROM {table}"
                result = pd.read_sql_query(count_query, self.conn)
                table_counts[table] = result['count'].iloc[0]
            except:
                table_counts[table] = 0
        
        print("\n📥 Data Tables:")
        for table, count in table_counts.items():
            if 'raw_' in table or 'processed_' in table:
                print(f"  {table}: {count:,} records")
        
        print("\n📊 Analysis Tables:")
        for table, count in table_counts.items():
            if table in ['key_insights', 'statistical_analysis', 'visualizations']:
                print(f"  {table}: {count:,} entries")
        
        # Top insights
        insights = self.get_insights_by_category()
        if not insights.empty:
            print(f"\n💡 Key Insights ({len(insights)} total):")
            for _, insight in insights.head(5).iterrows():
                print(f"  • {insight['insight_title']}")
        
        # Top states
        top_states = self.get_top_states_by_enrolments(5)
        if not top_states.empty:
            print(f"\n🏆 Top 5 States by Enrolments:")
            for _, state in top_states.iterrows():
                print(f"  {state['state']}: {state['total_enrolments']:,} enrolments")
        
        print(f"\n🗄️ Database location: {self.db_path.absolute()}")
    
    def close(self):
        """Close database connection"""
        if self.conn:
            self.conn.close()

def main():
    """Demonstrate database queries"""
    print("🔍 UIDAI Database Query Interface Demo")
    print("=" * 50)
    
    try:
        db_queries = UidaiDatabaseQueries()
        
        # Generate quick report
        db_queries.generate_quick_report()
        
        # Example queries
        print("\n📊 EXAMPLE QUERIES:")
        print("-" * 30)
        
        # Top states
        print("\n🏆 Top 5 States by Enrolments:")
        top_states = db_queries.get_top_states_by_enrolments(5)
        if not top_states.empty:
            for _, row in top_states.iterrows():
                print(f"  {row['state']}: {row['total_enrolments']:,} enrolments, {row['districts_covered']} districts")
        
        # Monthly trends
        print("\n📅 Monthly Enrolment Trends:")
        monthly = db_queries.get_monthly_trends('enrolment')
        if not monthly.empty:
            months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
            for _, row in monthly.iterrows():
                month_name = months[int(row['month'])-1] if row['month'] <= 12 else f"Month {row['month']}"
                print(f"  {month_name}: {row['total_activity']:,} total enrolments")
        
        # Insights summary
        print("\n💡 Insights Summary:")
        insights = db_queries.get_insights_by_category()
        if not insights.empty:
            categories = insights['insight_category'].value_counts()
            for category, count in categories.items():
                print(f"  {category}: {count} insights")
        
        db_queries.close()
        print("\n✅ Database query demo completed!")
        
    except FileNotFoundError:
        print("❌ Database not found. Please run database integration first:")
        print("   python src/database_integration.py")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()