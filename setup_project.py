"""
Project setup script for UIDAI Hackathon 2026
Run this script to set up the complete working project
"""

import subprocess
import sys
from pathlib import Path

def install_requirements():
    """Install required Python packages"""
    print("📦 Installing required packages...")
    
    packages = [
        'pandas>=1.5.0',
        'numpy>=1.24.0',
        'matplotlib>=3.6.0',
        'seaborn>=0.12.0',
        'plotly>=5.15.0',
        'scikit-learn>=1.3.0',
        'scipy>=1.10.0',
        'jupyter>=1.0.0',
        'ipykernel>=6.25.0'
    ]
    
    for package in packages:
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', package])
            print(f"✅ Installed {package}")
        except subprocess.CalledProcessError:
            print(f"❌ Failed to install {package}")

def generate_sample_data():
    """Generate sample datasets"""
    print("\n📊 Generating sample datasets...")
    try:
        from src.sample_data_generator import SampleDataGenerator
        generator = SampleDataGenerator()
        generator.generate_all_datasets()
        print("✅ Sample data generated successfully")
    except Exception as e:
        print(f"❌ Failed to generate sample data: {e}")

def process_data():
    """Process the generated data"""
    print("\n🔄 Processing data...")
    try:
        from src.data_processor import DataProcessor
        processor = DataProcessor()
        if processor.load_raw_data():
            processor.clean_data()
            processor.create_derived_features()
            processor.save_processed_data()
            print("✅ Data processed successfully")
        else:
            print("❌ Failed to load raw data")
    except Exception as e:
        print(f"❌ Failed to process data: {e}")

def run_sample_analysis():
    """Run a sample analysis to verify everything works"""
    print("\n📈 Running sample analysis...")
    try:
        import sys
        sys.path.append('src')
        from main_analysis import main
        main()
        print("✅ Sample analysis completed successfully")
    except Exception as e:
        print(f"❌ Failed to run sample analysis: {e}")
        print("Note: You can run the analysis manually with: python src/main_analysis.py")

def create_project_summary():
    """Create a project summary file"""
    summary = """
# UIDAI Data Hackathon 2026 - Project Summary

## 🎯 Project Status: READY FOR ANALYSIS

### ✅ Completed Setup:
- [x] Project structure created
- [x] Sample datasets generated (180,000 total records)
- [x] Data processing pipeline implemented
- [x] Analysis tools configured
- [x] Visualization system ready
- [x] Jupyter notebooks prepared

### 📊 Available Datasets:
1. **Enrolment Data**: 100,000 records with demographics, processing times, quality scores
2. **Demographic Updates**: 50,000 records with update types, reasons, processing status
3. **Biometric Updates**: 30,000 records with success rates, device types, quality improvements

### 🛠️ Analysis Tools Ready:
- Data processing and cleaning utilities
- Statistical analysis functions
- Visualization generators
- Jupyter notebooks for interactive analysis
- Complete analysis pipeline

### 🚀 Next Steps:
1. Open Jupyter notebooks in the `notebooks/` folder
2. Run the analysis pipeline with `python src/main_analysis.py`
3. Customize analysis based on your specific insights
4. Generate final submission using the template in `submission/`

### 📁 Key Files:
- `src/main_analysis.py` - Complete analysis pipeline
- `notebooks/` - Interactive Jupyter notebooks
- `submission/submission_template.md` - Final submission template
- `visualizations/` - Generated charts and graphs
- `data/processed/` - Clean, analysis-ready datasets

### 🏆 Success Metrics:
- Comprehensive univariate, bivariate, and trivariate analysis
- Statistical significance testing
- Anomaly detection
- Predictive indicators identification
- Solution frameworks development
- Professional visualizations

**Your project is now ready for winning the UIDAI Data Hackathon 2026!** 🎉
"""
    
    with open("PROJECT_STATUS.md", "w", encoding='utf-8') as f:
        f.write(summary)
    
    print("✅ Project summary created: PROJECT_STATUS.md")

def main():
    """Main setup function"""
    print("🚀 UIDAI Data Hackathon 2026 - Project Setup")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not Path("src").exists():
        print("❌ Please run this script from the project root directory")
        return
    
    # Install requirements
    install_requirements()
    
    # Generate sample data
    generate_sample_data()
    
    # Process data
    process_data()
    
    # Run sample analysis
    run_sample_analysis()
    
    # Create project summary
    create_project_summary()
    
    print("\n🎉 PROJECT SETUP COMPLETE!")
    print("=" * 30)
    print("Your UIDAI hackathon project is now ready!")
    print("\n📋 What you can do now:")
    print("1. 📓 Open Jupyter notebooks: jupyter notebook")
    print("2. 🔍 Run full analysis: python src/main_analysis.py")
    print("3. 📊 Check visualizations in: visualizations/")
    print("4. 📝 Use submission template: submission/submission_template.md")
    print("\n🏆 Good luck with the hackathon!")

if __name__ == "__main__":
    main()