import sqlite3
import pandas as pd

# Connect to the database
conn = sqlite3.connect("skillmirror.db")
c = conn.cursor()

# Fetch all records
data = c.execute("SELECT * FROM user_responses").fetchall()

# Convert to DataFrame for easy viewing
df = pd.DataFrame(data, columns=["ID","Name","Q1","Q2","Q3","Q4","Q5","Gemini Feedback","Timestamp"])
print(df)
