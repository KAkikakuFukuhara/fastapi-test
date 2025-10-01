from pydantic import BaseModel, ConfigDict


class DoneRespone(BaseModel):
    id: int

    model_config = ConfigDict(from_attributes=True)

