# column_mapper.py

import pandas as pd
import os
import openai
from dotenv import load_dotenv
import json

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

def load_source_csv(path="data/source.csv"):
    return pd.read_csv(path)

def load_target_schema(path="data/target_schema.json"):
    with open(path, "r") as file:
        return json.load(file)

def ask_gpt_to_map(source_columns, target_schema):
    prompt = f"""Map the following source columns to the best-matching target schema fields:

Source Columns: {source_columns}

Target Schema:
{json.dumps(target_schema, indent=2)}

Reply in JSON format like:
{{ "full_name": "name", "email_id": "email", ... }}
"""
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )
    return response.choices[0].message.content.strip()

def main():
    source_df = load_source_csv()
    target_schema = load_target_schema()
    source_columns = list(source_df.columns)

    print("🔍 Source Columns:", source_columns)
    print("🎯 Target Schema Fields:", [col["column"] for col in target_schema])

    mapping_json = ask_gpt_to_map(source_columns, target_schema)
    print("\n✅ Suggested Mapping:")
    print(mapping_json)

if __name__ == "__main__":
    main()
