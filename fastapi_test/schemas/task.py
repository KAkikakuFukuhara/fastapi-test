from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


class TaskBase(BaseModel):
    title: Optional[str] = Field(default=None, examples=["クリーニングを取りに行く"])


class TaskCreate(TaskBase):
    pass


class TaskCreateResponse(TaskCreate):
    id: int

    # https://zenn.dev/tk_resilie/articles/fastapi0100_pydanticv2#(%E6%8E%A8%E5%A5%A8)class-config-%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%8F-model_config-%3D-configdict()%E3%82%92%E4%BD%BF%E7%94%A8%E3%81%99%E3%82%8B
    model_config = ConfigDict(from_attributes=True)


class Task(TaskBase):
    id: int
    done: bool = Field(default=False, description="完了フラグ")

    model_config = ConfigDict(from_attributes=True)


