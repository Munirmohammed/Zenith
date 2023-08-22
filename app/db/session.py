from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

engine = create_engine('postgresql://user:pass@localhost/zenith')
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)