
import requests
import pandas as pd
from bs4 import BeautifulSoup

# Website URL
url = "https://realpython.github.io/fake-jobs/"

# Request headers
headers = {
    "User-Agent": "Mozilla/5.0"
}

try:
    # Send request
    response = requests.get(
        url,
        headers=headers,
        timeout=15
    )

    # Check HTTP response
    response.raise_for_status()

    print("Website connected successfully!")

    # Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all job cards
    jobs = soup.find_all("div", class_="card")

    job_data = []

    # Extract job information
    for job in jobs:

        title = job.select_one("h2.title.is-5")
        company = job.select_one("h3.company")
        location = job.select_one("p.location")
        date = job.select_one("time")

        job_data.append({
            "Job_Title": title.get_text(strip=True) if title else None,
            "Company": company.get_text(strip=True) if company else None,
            "Location": location.get_text(strip=True) if location else None,
            "Date": date.get_text(strip=True) if date else None
        })

    # Create DataFrame
    df = pd.DataFrame(job_data)

    # Remove duplicate records
    df.drop_duplicates(inplace=True)

    # Clean text columns
    for column in ["Job_Title", "Company", "Location"]:
        df[column] = df[column].str.strip()

    # Data quality checks
    print("\nDataset Information")
    print("-------------------")

    print("Total records:", len(df))
    print("Dataset shape:", df.shape)

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate records:", df.duplicated().sum())

    # Export CSV
    df.to_csv(
        "scraped_jobs.csv",
        index=False,
        encoding="utf-8-sig"
    )

    print("\nDataset exported successfully!")

except requests.exceptions.Timeout:
    print("Error: Website request timed out.")

except requests.exceptions.HTTPError as e:
    print("HTTP Error:", e)

except requests.exceptions.RequestException as e:
    print("Connection Error:", e)

except Exception as e:
    print("Unexpected Error:", e)

print(df.head(10))
print(df.tail(10))
print(df.sample(5))
print(df.info())