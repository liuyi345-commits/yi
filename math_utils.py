"""核心数学工具函数。"""


def safe_average(numbers):
    """返回 numbers 的平均值。

    修复点：当输入为空列表时，旧实现会触发 ZeroDivisionError；
    现在改为抛出更清晰的 ValueError。
    """
    if not numbers:
        raise ValueError("numbers 不能为空")
    return sum(numbers) / len(numbers)
