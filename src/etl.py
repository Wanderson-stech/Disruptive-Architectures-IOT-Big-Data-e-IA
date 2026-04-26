import pandas as pd
from sqlalchemy import create_engine

DB_USER = "postgres"
DB_PASSWORD = "211273"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "iot_db"

CSV_PATH = "data/IOT-temp.csv"


def extract_data():
    print("Lendo CSV...")
    return pd.read_csv(CSV_PATH)


def transform_data(df):
    print("Tratando dados...")

    df.rename(columns={
        "room_id/id": "device_id",
        "temp": "temperature",
        "noted_date": "timestamp",
        "out/in": "location_status"
    }, inplace=True)

    df["timestamp"] = pd.to_datetime(
        df["timestamp"],
        format="%d-%m-%Y %H:%M"
    )

    df.dropna(inplace=True)
    df.drop_duplicates(inplace=True)

    return df


def load_data(df):
    print("Enviando para PostgreSQL...")

    engine = create_engine(
        f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )

    df.to_sql(
        "temperature_readings",
        engine,
        if_exists="replace",
        index=False
    )

    print("Dados inseridos com sucesso!")


if __name__ == "__main__":
    df = extract_data()
    df = transform_data(df)
    load_data(df)