from pydantic import BaseModel, ConfigDict


class Output(BaseModel):
    model_config = ConfigDict(strict=True, extra="allow")


class ErrorDetail(Output):
    model_config = ConfigDict(strict=True, extra="forbid")
    detail: str


CONFLICT: dict[int | str, dict[str, object]] = {
    409: {"model": ErrorDetail, "description": "更新状態が変わりました。"}
}
