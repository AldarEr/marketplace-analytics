import os
from sqlalchemy import create_engine, text
from pathlib import Path
import pandas as pd

from dotenv import load_dotenv

load_dotenv()

print(os.getenv("POSTGRES_USER"))

user = os.getenv("POSTGRES_USER")
password = os.getenv("POSTGRES_PASSWORD")
host = os.getenv("POSTGRES_HOST")
port = os.getenv("POSTGRES_PORT")
db = os.getenv("POSTGRES_DB")

print(user, password, host, port, db)

engine = create_engine(f"postgresql://{user}:{password}@{host}:{port}/{db}")

with engine.connect() as conn:
    result = conn.execute(text("Select 1"))
    print(result.scalar())

with engine.begin() as conn:
    conn.execute(text("CREATE schema IF NOT EXISTS raw"))
print("Schema raw ready")

raw_dir = Path("data/raw")
for file in raw_dir.glob("*.csv"):
    print(file.name,"->",file.stem)

for file in raw_dir.glob("*.csv"):
    df = pd.read_csv(file)
    df.to_sql(file.stem, engine, schema="raw", if_exists="replace", index=False)
    print(f"{file.stem}: {len(df)} rows")