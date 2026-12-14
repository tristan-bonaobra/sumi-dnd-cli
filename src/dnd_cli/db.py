from sqlalchemy import create_engine

# Surprise! Hardcoded link! Don't worry, I thought this through.
# See tristan-bonaobra/sumi-dnd-ingest for readonly role privileges.
OFFICIAL_READONLY = "postgresql://readonly:b7597730b8f4107acfd7db7dec9ba6d8@ep-weathered-mountain-b3chjyq0-pooler.c-4.ap-southeast-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"

print("Leave blank to connect to the official database.")

database_url = input("Enter Database URL: ")
if not database_url.strip(): database_url = OFFICIAL_READONLY

print()

def get_engine():
    engine = create_engine(
        database_url,
        pool_pre_ping=True,
        pool_recycle=300,
    )
    return engine