from sqlalchemy import create_engine

def get_engine():
    username="postgres"
    password= "160803"
    host = "localhost"
    port="5432"
    database = "etlmap_db"
    
    db_url=f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}"
    engine=create_engine(db_url)
    return engine