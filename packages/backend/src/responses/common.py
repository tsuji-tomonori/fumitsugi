from pydantic import BaseModel, ConfigDict


class Output(BaseModel):
    model_config = ConfigDict(strict=True, extra="allow")


class ErrorDetail(Output):
    detail: str


CONFLICT = {409: {"model": ErrorDetail, "description": "更新状態が変わりました。"}}
