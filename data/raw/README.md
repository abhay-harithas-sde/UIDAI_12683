# Raw Data Directory

## UIDAI Dataset Files

Place the official UIDAI datasets in this directory:

### Expected Files:
1. **Enrolment Data**: `enrolment_data.csv` (or similar)
   - Contains Aadhaar enrolment records
   - Demographic information, timestamps, geographic data

2. **Demographic Update Data**: `demographic_update_data.csv` (or similar)
   - Records of demographic information updates
   - Update types, timestamps, user segments

3. **Biometric Update Data**: `biometric_update_data.csv` (or similar)
   - Biometric update records
   - Update frequencies, success rates, patterns

### Data Access:
- Download datasets from the official UIDAI hackathon portal
- Ensure you have proper access credentials
- Follow data usage guidelines and terms of service

### File Naming:
- Keep original file names if possible
- Update the `data_processor.py` file if names differ
- Document any naming changes in this README

### Data Security:
- Do not commit actual data files to version control
- Keep datasets secure and follow privacy guidelines
- Use only for hackathon purposes as specified in T&C