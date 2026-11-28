from datetime import UTC, datetime


class Problem(Exception):
    def __init__(self, code, message):
        self.code = code
        super().__init__(message)


def require(condition, code=403, message="この操作を行う権限がありません。"):
    if not condition:
        raise Problem(code, message)


def now():
    return datetime.now(UTC).isoformat()
