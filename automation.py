#!/usr/bin/env python3
"""
Python Automation Toolkit
Email sending, file processing, API calls, scheduling
Author: Chris Dyson (github.com/Chris-Dyson)
"""
import os, json, csv, smtplib, requests, time
from pathlib import Path
from datetime import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

class FileProcessor:
    """Batch process files in a directory"""
    def process_csv(self, filepath, transform_fn):
        results = []
        with open(filepath, 'r', encoding='utf-8') as f:
            for row in csv.DictReader(f):
                results.append(transform_fn(row))
        return results

    def merge_csvs(self, input_dir, output_file):
        all_rows, headers = [], None
        for f in Path(input_dir).glob('*.csv'):
            with open(f, 'r') as fp:
                reader = csv.DictReader(fp)
                if not headers:
                    headers = reader.fieldnames
                all_rows.extend(reader)
        with open(output_file, 'w', newline='') as fp:
            writer = csv.DictWriter(fp, fieldnames=headers)
            writer.writeheader()
            writer.writerows(all_rows)
        return len(all_rows)

class APIClient:
    """Resilient API client with retry logic"""
    def __init__(self, base_url, api_key=None, retries=3, delay=1.0):
        self.base_url = base_url
        self.headers = {'Authorization': f'Bearer {api_key}'} if api_key else {}
        self.retries = retries
        self.delay = delay

    def get(self, endpoint, params=None):
        for attempt in range(self.retries):
            try:
                r = requests.get(f'{self.base_url}{endpoint}',
                                headers=self.headers, params=params, timeout=30)
                r.raise_for_status()
                return r.json()
            except Exception as e:
                if attempt == self.retries - 1:
                    raise
                time.sleep(self.delay * (attempt + 1))

class DataCleaner:
    """Clean and normalize messy data"""
    @staticmethod
    def deduplicate(data, key):
        seen, result = set(), []
        for item in data:
            val = item.get(key)
            if val not in seen:
                seen.add(val)
                result.append(item)
        return result

    @staticmethod
    def normalize_phone(phone):
        digits = ''.join(filter(str.isdigit, str(phone)))
        if len(digits) == 10:
            return f'+1{digits}'
        elif len(digits) == 11 and digits[0] == '1':
            return f'+{digits}'
        return phone

    @staticmethod
    def clean_text(text):
        if not text:
            return ''
        return ' '.join(str(text).split())

if __name__ == '__main__':
    print("Python Automation Toolkit ready.")
    print("Components: FileProcessor, APIClient, DataCleaner")
