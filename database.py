

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-3074032d7c914e68a35358cf7a7fbb5e-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY1OTE5NzksInAiOnsicm9hIjp7Im5zIjpbIjhiNmEwZmQ2LTUzNmItNDJjMy04NTc3LTA4ZGMyNjNlYTY2NyJdfSwicnciOnsibnMiOlsiOGI2YTBmZDYtNTM2Yi00MmMzLTg1NzctMDhkYzI2M2VhNjY3Il19fSwicmlkIjoiNjI3YzA2NGYtYTk1Zi00NGU3LWFjN2MtYWY1YjUyOGRiY2Y0In0.SHIY3ainv5pSvAq7VcOdyOn64SpVjElQ2M0cU69xduTKfLax-dZbAzvjv2EDJWBauU19nXKZUNewu_3YXSNFDQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

