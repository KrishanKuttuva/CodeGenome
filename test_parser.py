
from app.services.code_parser import PythonCodeParser


sample_code = """
import os
import requests
from pathlib import Path


class RepositoryAnalyzer:

    def __init__(self, repository_url):
        self.repository_url = repository_url

    def analyze(self, path):
        return self.read_file(path)

    def read_file(self, path):
        return open(path).read()


def calculate_complexity(source_code):
    return len(source_code)
"""


parser = PythonCodeParser()

result = parser.parse_file(
    "sample.py",
    sample_code
)

print("\nCODE ANALYSIS RESULT")
print("====================")

print(result)

print("\nMETHOD EXTRACTION CHECK")
print("=======================")

for class_data in result["classes"]:
    print("Class:", class_data["name"])
    print("Methods:", [
        method["name"] for method in class_data["methods"]
    ])
