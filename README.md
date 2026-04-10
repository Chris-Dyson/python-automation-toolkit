# Python Automation Toolkit

A reusable Python toolkit for common automation tasks: file processing, API calls with retry logic, and data cleaning.

## Components

### FileProcessor
- Batch CSV processing with transform functions
- Merge multiple CSVs into one

### APIClient
- Resilient HTTP client with automatic retries
- Exponential backoff on failures

### DataCleaner
- Deduplication by key field
- Phone number normalization
- Text cleaning and normalization

## Quick Start

```python
from automation import DataCleaner, FileProcessor, APIClient

# Clean and deduplicate a list
cleaner = DataCleaner()
unique_contacts = cleaner.deduplicate(contacts, key='email')

# Process CSV files in batch
processor = FileProcessor()
results = processor.process_csv('data.csv', lambda row: {
    'name': cleaner.clean_text(row['name']),
    'phone': cleaner.normalize_phone(row['phone'])
})
```

Built by [Chris Dyson](https://github.com/Chris-Dyson) — available for hire on Freelancer.com
