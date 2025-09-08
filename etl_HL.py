def extract_data():
    # Incrementally extract data from API or DB
    pass
def transform_data(raw_data):
    # clean, validate, and enrich data
    pass
def load_data(clean_data):
    # Load data into target system
    pass

def main():
    raw = extract_data()
    clean = transform_data(raw)
    load_data(clean)