import os
import shodan
import pandas as pd
import matplotlib.pyplot as plt
from tabulate import tabulate
from dotenv import load_dotenv
from datetime import date

# Load .env
load_dotenv()
API_KEY = os.getenv("SHODAN_API_KEY")
COUNTRY = os.getenv("COUNTRY", "IL")

api = shodan.Shodan(API_KEY)

# Queries
queries = {
    "RDP (3389)": f'port:3389 country:"{COUNTRY}"',
    "SSH (22)": f'port:22 country:"{COUNTRY}"',
    "Cameras": f'title:"webcam" country:"{COUNTRY}"',
    "Elasticsearch (9200)": f'port:9200 country:"{COUNTRY}"',
    "MongoDB (27017)": f'port:27017 country:"{COUNTRY}"',
    "Redis (6379)": f'port:6379 country:"{COUNTRY}"',
    "MySQL (3306)": f'port:3306 country:"{COUNTRY}"',
    "ICS/Modbus (502)": f'port:502 country:"{COUNTRY}"',
}

# Results
results = {}
for name, query in queries.items():
    count = api.count(query)["total"]
    results[name] = count

# Print table
print("\n=== Exposure Results ===\n")
print(tabulate(results.items(), headers=["Service", "Total"], tablefmt="github"))

# Save outputs
today = date.today().isoformat()
output_dir = os.path.join(os.getcwd(), "outputs")
os.makedirs(output_dir, exist_ok=True)

csv_path = os.path.join(output_dir, f"exposure_counts_{today}.csv")
png_path = os.path.join(output_dir, f"exposure_bar_{today}.png")

# Save CSV
pd.DataFrame(results.items(), columns=["Service", "Total"]).to_csv(csv_path, index=False)

# Save bar chart
plt.figure(figsize=(10, 6))
plt.bar(results.keys(), results.values())
plt.xticks(rotation=45, ha="right")
plt.ylabel("Total Exposed Hosts")
plt.title(f"Exposed Services in {COUNTRY} ({today})")
plt.tight_layout()
plt.savefig(png_path)

print(f"\nSaved CSV: {csv_path}")
print(f"Saved Chart: {png_path}")
