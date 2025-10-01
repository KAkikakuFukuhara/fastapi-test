from sqlalchemy.orm import DeclarativeMeta

from fastapi_test.db import engine, Base
from fastapi_test.models import task


def reset_database():
    if isinstance(Base, DeclarativeMeta):
        Base.metadata.drop_all(bind=engine)
        Base.metadata.create_all(bind=engine)
    else:
        raise Exception


if __name__ == "__main__":
    reset_database()
