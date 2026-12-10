# Web-Scraping-Job-Listings

## Project Overview

This project is part of **Task 1: Web Scraping** of my CodeAlpha Data Analytics Internship.

The objective was to collect job listing information from a website using Python, extract relevant details, organize the collected information into a structured dataset, and export it as a CSV file.

## Website Used

[Real Python – Fake Jobs](https://realpython.github.io/fake-jobs/)

**Note:** This website provides fictional job listings for web scraping practice. The collected data does not represent actual job vacancies.

## Technologies Used

- Python
- Requests
- BeautifulSoup
- Pandas

## Data Extracted

The scraper collects the following information:

- Job Title
- Company Name
- Location
- Posting Date

## Project Workflow

1. Sent an HTTP request to the website using the Requests library.
2. Parsed the webpage HTML using BeautifulSoup.
3. Inspected HTML elements and identified the relevant CSS selectors.
4. Extracted job titles, company names, locations, and posting dates.
5. Stored the extracted information in a Pandas DataFrame.
6. Checked for missing values and duplicate records.
7. Exported the final dataset into a CSV file.

## Dataset Information

| Description | Result |
|---|---:|
| Total Records | 100 |
| Total Columns | 4 |
| Missing Values | 0 |
| Duplicate Rows | 0 |

## Project Files

- `job_scraper.py` – Python script used for web scraping.
- `scraped_jobs.csv` – Exported dataset containing the collected job listings.

## How to Run the Project

**1. Install the required libraries**

```bash
pip install requests beautifulsoup4 pandas
```

**2. Run the Python script**

```bash
python job_scraper.py
```

**3. Output**

The script creates `scraped_jobs.csv` containing the extracted job listing information.

## Key Learning Outcomes

Through this project, I practiced:

- Understanding webpage HTML structure.
- Using Requests to retrieve webpage content.
- Extracting information with BeautifulSoup.
- Working with CSS selectors.
- Creating and cleaning datasets using Pandas.
- Handling exceptions and HTTP errors.
- Exporting structured data into CSV format.

## Internship

**Organization:** CodeAlpha  
**Task:** Task 1 – Web Scraping  
**Domain:** Data Analytics
