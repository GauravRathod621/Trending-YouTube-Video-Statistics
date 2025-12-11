📌 YouTube Trending Videos — Data Cleaning & EDA (India Dataset)
A complete end-to-end Data Cleaning + Exploratory Data Analysis project performed on the YouTube Trending Videos dataset (India).
This project showcases strong skills in data preprocessing, cleaning pipelines, visualization, and insights extraction.

🚀 Project Highlights
Cleaned 37,000+ rows of raw YouTube data
Removed 4,263 duplicate rows
Handled missing values and standardized text
Converted date formats
Merged category names from JSON metadata
Detected outliers using IQR method
Created 5+ visualizations for insights

🧹 Data Cleaning Steps
Dropped duplicate entries
Cleaned and standardized column names
Filled missing values (e.g., description)
Converted incorrect date formats
Cleaned text columns using string operations
Merged dataset with YouTube category metadata
Exported two cleaned datasets
INvideos_cleaned.csv
INvideos_final.csv

📊 EDA Insights (Key Findings)

🔥 Trending Video Count by Category
Top categories:
Entertainment
News & Politics
Music

🔥 Highest Total Views by Category
Entertainment
Music
Film & Animation

🔥 Engagement Pattern
Strong positive correlation between:
Views ↔ Likes
Likes ↔ Comments

📈 Visualizations Included

Stored in /outputs/:
views_distribution.png
category_video_counts.png
category_total_views.png
likes_vs_views.png
correlation_heatmap.png

🗂️ Project Structure
YT_cleaning_project/
│── dataset/
│── outputs/
│── scripts/
│── README.md
│── requirements.txt

🛠 Tech Stack Used

Python
Pandas
Matplotlib
Seaborn
JSON Handling
VS Code

▶️ How to Run
Install dependencies:
pip install -r requirements.txt
Run the script:
python scripts/cleaning.py

👤 Author

Gaurav Rathod
Data Analyst | SQL | Python | EDA | Visualization
(www.linkedin.com/in/gaurav-rathod-95141b350 and )