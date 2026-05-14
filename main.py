#This is just to prove that commit works

import requests
from bs4 import BeautifulSoup
import smtplib
import pandas as pd
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import time
import schedule
from dotenv import load_dotenv
import os



load_dotenv()
APP_PASSWORD = os.getenv("APP_PASSWORD")
from_email = os.getenv("from_email")
to_email = os.getenv("to_email")

# website url
url = "https://www.bbc.com/"

# get html
response = requests.get(url)


# convert html into searchable structure
soup = BeautifulSoup(response.text, "html.parser")

# find elements
news = soup.select("h2.sc-feaf8701-3")
list_of_news = []


# loop through results
for i in range(len(news)-5):
    list_of_news.append(f"{i+1}. {news[i].text}")
    

headings = [h.strip() for h in list_of_news if h]
headings = list(dict.fromkeys(headings))

df = pd.DataFrame(headings, columns=["BBC News Today Latest"])

html_table = df.to_html(index=False)



html_output = html = f"""
<html>
<head>
<style>

/* Page background */
body {{
    background-color: #f4f6f9;
    font-family: Arial, sans-serif;
    padding: 20px;
}}

/* Table styling */
table {{
    border-collapse: collapse;
    width: 100%;
    background: white;
    border-radius: 10px;
    overflow: hidden;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
}}

/* Header style */
th {{
    background-color: #1a73e8;
    color: white;
    padding: 14px;
    font-size: 16px;
    text-align: left;
}}

/* Cells */
td {{
    padding: 12px;
    border-bottom: 1px solid #eee;
    font-size: 14px;
}}

/* Zebra rows */
tr:nth-child(even) {{
    background-color: #fafafa;
}}

/* Hover effect (news website feel) */
tr:hover {{
    background-color: #e8f0fe;
    transition: 0.2s;
    cursor: pointer;
}}

/* Title style */
h2 {{
    color: #1a73e8;
    text-align: center;
    margin-bottom: 20px;
}}

</style>
</head>

<body>

<h2>📰 BBC News Today</h2>
{html_table}

</body>
</html>
"""

# __________________________________________________________________-








#create email
msg = MIMEMultipart()
msg["Subject"] = 'MY BBC News'
msg["From"] = from_email
msg['To'] = to_email
msg.attach(MIMEText(html_output, "html"))


def job():
    
    print("running")
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(from_email, APP_PASSWORD)

    server.send_message(msg)

    server.quit()
    print("Email sent ")


target_time = "13:07"
schedule.every().day.at(target_time).do(job)



while True:

    schedule.run_pending()
    time.sleep(1)
    
