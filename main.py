# main.py

from src.ingestion.read_source_file import read_source_file

data = read_source_file(".\\data\\raw\\naukri_jobs.csv")
print(data)