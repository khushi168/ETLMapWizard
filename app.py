from utils.schema_reader import get_table_schema, get_csv_schema

def test():
    print("\n📋 Target DB Table Schema:")
    db_schema = get_table_schema("customers")
    print(db_schema)

    print("\n📄 Source CSV Schema:")
    csv_schema = get_csv_schema("data/sample_customer_data.csv")
    print(csv_schema)

if __name__ == "__main__":
    test()
