import pandas as pd
import psycopg2
from sqlalchemy import create_engine
from db.config import DB_CONFIG

def connect_db():
    return psycopg2.connect(**DB_CONFIG)

def get_engine():
    return create_engine(
        f"postgresql+psycopg2://{DB_CONFIG['user']}:{DB_CONFIG['password']}@{DB_CONFIG['host']}:{DB_CONFIG['port']}/{DB_CONFIG['database']}"
    )

def init_db():
    conn = connect_db()
    cur = conn.cursor()

    # Create tables
    cur.execute("""
        CREATE TABLE IF NOT EXISTS providers (
            provider_id SERIAL PRIMARY KEY,
            name TEXT,
            type TEXT,
            address TEXT,
            city TEXT,
            contact TEXT
        );
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS receivers (
            receiver_id SERIAL PRIMARY KEY,
            name TEXT,
            type TEXT,
            city TEXT,
            contact TEXT
        );
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS food_listings (
            food_id SERIAL PRIMARY KEY,
            food_name TEXT,
            quantity INTEGER,
            expiry_date DATE,
            provider_id INTEGER REFERENCES providers(provider_id),
            provider_type TEXT,
            location TEXT,
            food_type TEXT,
            meal_type TEXT
        );
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS claims (
            claim_id SERIAL PRIMARY KEY,
            food_id INTEGER REFERENCES food_listings(food_id),
            receiver_id INTEGER REFERENCES receivers(receiver_id),
            status TEXT,
            timestamp TIMESTAMP
        );
    """)

    conn.commit()
    cur.close()
    conn.close()

    # Load CSVs using SQLAlchemy engine
    engine = get_engine()
    datasets = {
        "providers": "datasets/providers_data.csv",
        "receivers": "datasets/receivers_data.csv",
        "food_listings": "datasets/food_listings_data.csv",
        "claims": "datasets/claims_data.csv"
    }

    for table, path in datasets.items():
        df = pd.read_csv(path)
        df.to_sql(table, engine, if_exists='append', index=False, method='multi')

if __name__ == "__main__":
    init_db()
