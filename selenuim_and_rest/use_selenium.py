
from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import pandas as pd
import time

# Open Browser


service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.maximize_window()

url = "https://docs.cyberark.com/pam-self-hosted/10.10/en/content/pas%20inst/endoflifepolicy.htm"

driver.get(url)

time.sleep(5)

# Find ALL tables using XPath


tables = driver.find_elements(By.XPATH, "//table")

print("Total Tables Found:", len(tables))

all_tables = []

# Read one table at a time


for index, table in enumerate(tables):

    print(f"\nReading Table {index+1}")

    rows = table.find_elements(By.XPATH, ".//tr")

    data = []

    for row in rows:

        cells = row.find_elements(By.XPATH, ".//th | .//td")

        row_data = [cell.text.strip() for cell in cells]

        data.append(row_data)

    # First row becomes column names
    df = pd.DataFrame(data[1:], columns=data[0])

    print(df.head())

    all_tables.append(df)

# Append all tables

final_df = pd.concat(all_tables, ignore_index=True)

print("\nFinal Combined Table\n")

print(final_df)

# Save CSV


final_df.to_csv("CyberArk_All_Tables.csv", index=False)

print("\nCSV Saved Successfully!")

driver.quit()