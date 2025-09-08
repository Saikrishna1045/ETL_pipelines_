import pandas as pd
from sqlalchemy import create_engine


def extract():
    return pd.read_csv('sales_data.csv')

def transform(data):
    data['date'] = pd.to_datetime(data['date'])
    
    data = data[data['amount'] > 0]
    
    data['tax-amount'] = data['amount'] * 0.1
    
    return data

def load(data):
    
    engine = create_engine('sqlite:///sales.db')
    data.to_sql('processed_sales', con=engine, if_exists='replace', index=False)
    
if __name__ == "__main__":
    raw_data = extract()
    processed_data = transform(raw_data)
    load(processed_data)
    
    print("ETL process completed successfully.")