from pydantic import BaseModel, Field
from typing import Annotated, Literal, Union


class ModelA(BaseModel):
    type: Literal["a"] = "a"
    value_a: str
    count: int = 0


class ModelB(BaseModel):
    type: Literal["b"] = "b"
    value_b: str
    score: float = 0.0


# Discriminated Union using the 'type' field as discriminator
type QueryModel = Annotated[
    Union[ModelA, ModelB],
    Field(discriminator="type")
]

