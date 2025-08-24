Shodan Oct 7 Exposure Project
📌 Overview

This project uses the Shodan API to measure the exposure of critical services in Israel after the October 7th, 2023 events, highlighting the digital attack surface of the country.
The goal is awareness only – no scanning, no exploitation, no sensitive details.
We only rely on Shodan’s public search API with count queries.

⚙️ Features

Automated Shodan queries for common services (RDP, SSH, Cameras, Databases, ICS).

Exports results as:

CSV file with service counts

Bar chart (.png) for easy visualization

Clean console output with tabulated results.

Configurable target country (default: Israel).

🛠 Installation
1. Clone or download this repository
git clone https://github.com/<your-user>/shodan-oct7-exposure.git
cd shodan-oct7-exposure

2. Create virtual environment & install requirements
python -m venv .venv
.\.venv\Scripts\activate   # On Windows
source .venv/bin/activate  # On Linux/Mac

pip install -r requirements.txt

3. Configure API key

Copy .env.example → .env

Edit .env and add your Shodan API key:

SHODAN_API_KEY=your_api_key_here
COUNTRY=IL

▶️ Usage

Run:

python main.py


You will get:

Console output with exposed service counts.

Results saved to outputs/:

exposure_counts_YYYY-MM-DD.csv

exposure_bar_YYYY-MM-DD.png

Example console output:

=== Exposure Results ===

| Service              | Total  |
|----------------------|--------|
| RDP (3389)           | 45565  |
| SSH (22)             | 70614  |
| Cameras              | 9      |
| Elasticsearch (9200) | 41441  |
...

📊 Example Visualization

Bar chart of exposed services:
(example image to be added)

⚠️ Ethical Notice

This project is for educational and awareness purposes only.

No scanning, attacking, or identifying specific targets.

Do not publish IPs, hostnames, or sensitive screenshots.

Always follow Shodan’s Terms of Service
.

📌 Use Cases

Raise awareness on LinkedIn, conferences, or internal cyber workshops.

Compare exposure trends between countries.

Encourage organizations to harden internet-facing services.

📄 License

MIT License – feel free to fork and adapt.
