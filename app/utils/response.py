"""统一响应格式封装"""


def success(data=None, message="ok"):
    """成功响应"""
    result = {"code": 0, "message": message}
    if data is not None:
        result["data"] = data
    return result


def error(code=400, message="error"):
    """错误响应"""
    return {"code": code, "message": message}
