import os
from src.utils.logger import logger


SUPPORTED_EXTENSIONS = ['csv','json','xml','xlsx','tsv','psv']
MANDATORY_COLUMNS = ["Role","Company","Salary","Job Links"]
EXPECTED_COLUMNS = ["Role","Company","Experience","Salary","Location","Posted Date","Job Links"]

    #Check file validation
# Check if file exists
def check_file_exists(filepath):
    is_file_exists = False
    logger.info("Starting file exists validation: %s", filepath)
    if os.path.isfile(filepath):
        is_file_exists = True
    return is_file_exists

# Check file extension 
def check_file_extension(filename):
    logger.info("Starting file extension validation")
    is_extension = False
    if filename.lower().split('.')[-1] in SUPPORTED_EXTENSIONS:
        is_extension = True
        logger.info("File extension is validated")
    return is_extension

# Check file is not empty
def check_file_size(filepath):
    is_file_size = False
    logger.info("Starting validation of file size: %s", os.path.getsize(filepath))
    if os.path.getsize(filepath) > 0:
        is_file_size = True
        logger.info("File size is validated")
    return is_file_size

    # Check data validation
# Check mandatory columns
def check_mandatory_columns(df,mandatory_column):
    missing_column = [col for col in mandatory_column if col not in df.columns]
    if missing_column:
        logger.error(f"Missing mandatory column: {', '.join(missing_column)}")
        return False
    return True
    
    

# Check duplicate columns
def check_duplicate_columns(df):
    
    total_columns = df.columns.to_list()
    unique_columns = set(total_columns)
    is_duplicate_exists = True
    logger.info("Starting duplicate column validation")
    if len(total_columns) == len(unique_columns):
        is_duplicate_exists = False
        logger.info("No duplicate columns found")
    return is_duplicate_exists

# Check row count
def check_row_count(df):
    is_row_count_valid = False
    if len(df) > 0:
        is_row_count_valid = True
        logger.info("Row count is valid")
    return is_row_count_valid

