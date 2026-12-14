"""Section 1.5: Python 常见语法与数据类型应用练习（20 题）"""

from collections import Counter, defaultdict


# ============================================================================
# 模块一：字符串与文本处理（1-5）
# ============================================================================

def clean_log_line(log: str) -> list[str]:
    """1. 日志行清洗与拆分

    去除字符串首尾空格，按 '|' 拆分，并去掉每段多余空格。
    若输入为空字符串或仅包含空白字符，返回空列表 []。

    示例:
        >>> clean_log_line("  [ERROR] 2026-12-14 | user_id=42 | Timeout  ")
        ['[ERROR] 2026-12-14', 'user_id=42', 'Timeout']
    """
    raise NotImplementedError


def filter_data_files(filenames: list[str]) -> list[str]:
    """2. 批量文件后缀校验

    忽略大小写，筛选出所有以 '.csv' 或 '.json' 结尾的文件名，
    保留原文件名及原顺序。

    示例:
        >>> filter_data_files(["a.py", "b.CSV", "c.txt", "d.json"])
        ['b.CSV', 'd.json']
    """
    raise NotImplementedError


def mask_phone_number(phone: str) -> str:
    """3. 敏感信息脱敏

    将 11 位纯数字手机号中间 4 位替换为 '****'。
    若长度不是 11 位或包含非数字字符，返回 'Invalid'。

    示例:
        >>> mask_phone_number("13812345678")
        '138****5678'
    """
    raise NotImplementedError


def format_student_score(student: dict) -> str:
    """4. 模板字符串动态填充

    接收包含 'name' 和 'score' 键的字典，返回格式化字符串（分数保留两位小数）。

    示例:
        >>> format_student_score({"name": "Alice", "score": 95.678})
        '学生 Alice 的最终得分：95.68 分'
    """
    raise NotImplementedError


def normalize_words(text: str) -> list[str]:
    """5. 词频标准化

    去掉常见标点符号（, . ! ?），全部转为小写，返回按空白字符切分后的单词列表。

    示例:
        >>> normalize_words("Hello, world! Hello Python...")
        ['hello', 'world', 'hello', 'python']
    """
    raise NotImplementedError


# ============================================================================
# 模块二：列表、元组与推导式（6-10）
# ============================================================================

def flatten_nested_list(nested: list[list[int]]) -> list[int]:
    """6. 扁平化嵌套列表

    将二维列表展平为一维列表。

    示例:
        >>> flatten_nested_list([[1, 2], [3, 4, 5], [], [6]])
        [1, 2, 3, 4, 5, 6]
    """
    raise NotImplementedError


def find_failing_scores(scores: list[int | float]) -> list[tuple[int, int | float]]:
    """7. 带索引的条件筛选

    返回所有不及格（小于 60）成绩的 (索引, 分数) 元组列表。

    示例:
        >>> find_failing_scores([55, 80, 42, 90])
        [(0, 55), (2, 42)]
    """
    raise NotImplementedError


def calculate_total_revenue(prices: list[float], quantities: list[int]) -> float:
    """8. 双列表配对计算

    根据商品单价列表与销量列表计算总销售额。

    示例:
        >>> calculate_total_revenue([10.0, 25.5, 8.0], [3, 2, 5])
        121.0
    """
    raise NotImplementedError


def sort_student_scores(records: list[tuple[str, int]]) -> list[tuple[str, int]]:
    """9. 多条件自定义排序

    按分数降序排列；分数相同时按姓名升序排列。
    返回新列表，不修改原列表。

    示例:
        >>> sort_student_scores([("Tom", 85), ("Bob", 92), ("Amy", 92), ("Dan", 70)])
        [('Amy', 92), ('Bob', 92), ('Tom', 85), ('Dan', 70)]
    """
    raise NotImplementedError


def sliding_window_slices(items: list, k: int) -> list[list]:
    """10. 滑动窗口切片

    返回列表中所有长度为 k 的连续子列表。
    若 k <= 0 或 k > len(items)，返回空列表 []。

    示例:
        >>> sliding_window_slices([1, 2, 3, 4, 5], 3)
        [[1, 2, 3], [2, 3, 4], [3, 4, 5]]
    """
    raise NotImplementedError


# ============================================================================
# 模块三：字典与集合（11-15）
# ============================================================================

def count_words(words: list[str]) -> dict[str, int]:
    """11. 安全取值与默认值累加

    统计每个单词出现的次数并返回字典（建议使用 dict.get，不要用 Counter）。

    示例:
        >>> count_words(["apple", "banana", "apple", "orange", "banana", "apple"])
        {'apple': 3, 'banana': 2, 'orange': 1}
    """
    raise NotImplementedError


def group_by_department(employees: list[dict[str, str]]) -> dict[str, list[str]]:
    """12. 按属性分组

    将员工列表按 'dept' 字段分组，值为对应部门员工的 'name' 列表。

    示例:
        >>> group_by_department([
        ...     {"name": "A", "dept": "IT"},
        ...     {"name": "B", "dept": "HR"},
        ...     {"name": "C", "dept": "IT"},
        ... ])
        {'IT': ['A', 'C'], 'HR': ['B']}
    """
    raise NotImplementedError


def merge_configs(default_cfg: dict, user_cfg: dict) -> dict:
    """13. 字典合并与覆盖

    合并默认配置和用户配置，用户配置优先覆盖默认配置。
    返回新字典，不能修改原 default_cfg 或 user_cfg。

    示例:
        >>> merge_configs({"timeout": 30, "debug": False}, {"timeout": 10})
        {'timeout': 10, 'debug': False}
    """
    raise NotImplementedError


def analyze_active_users(day1: set[str], day2: set[str]) -> dict[str, set[str]]:
    """14. 集合查重与差异分析

    返回包含以下三个键的字典：
        - 'retained': 留存用户（两天都活跃）
        - 'new': 新增用户（仅 day2 活跃）
        - 'total': 总去重用户（两天并集）

    示例:
        >>> analyze_active_users({"u1", "u2", "u3"}, {"u2", "u3", "u4"})
        {'retained': {'u2', 'u3'}, 'new': {'u4'}, 'total': {'u1', 'u2', 'u3', 'u4'}}
    """
    raise NotImplementedError


def filter_and_invert_dict(data: dict[str, int], threshold: int = 10) -> dict[int, str]:
    """15. 字典键值过滤与反转

    筛选出值严格大于 threshold 的项，并将键和值互换。

    示例:
        >>> filter_and_invert_dict({"a": 1, "b": 15, "c": 8, "d": 20})
        {15: 'b', 20: 'd'}
    """
    raise NotImplementedError


# ============================================================================
# 模块四：函数特性与常用内置工具（16-20）
# ============================================================================

def calc_total(*args: float, discount: float = 1.0) -> float:
    """16. 可变参数求和工具

    接收任意数量的价格参数，求和后乘以折扣 discount，返回保留两位小数的结果。

    示例:
        >>> calc_total(10.5, 20, 9.5, discount=0.8)
        32.0
    """
    raise NotImplementedError


def check_user_ages(users: list[dict[str, int]]) -> tuple[bool, bool]:
    """17. 全量与存在性校验

    接收包含 'age' 键的用户字典列表，返回二元组 (all_adults, has_minor)：
        - all_adults: 是否所有人都已成年（age >= 18）
        - has_minor: 是否存在未成年人（age < 18）

    示例:
        >>> check_user_ages([{"age": 20}, {"age": 17}, {"age": 25}])
        (False, True)
    """
    raise NotImplementedError


def append_log(msg: str, logs: list[str] | None = None) -> list[str]:
    """18. 避免可变默认参数陷阱

    将 msg 添加到 logs 列表并返回。
    确保连续多次不传 logs 调用时，各自返回独立的新列表，不会互相污染。

    示例:
        >>> append_log("start")
        ['start']
        >>> append_log("next")
        ['next']
    """
    raise NotImplementedError


def top_k_status_codes(codes: list[int], k: int = 2) -> list[tuple[int, int]]:
    """19. 高频 Top-K 统计

    找出出现次数最多的前 k 个状态码及其次数，返回 [(状态码, 次数), ...]。

    示例:
        >>> top_k_status_codes([200, 404, 200, 500, 200, 404, 503], k=2)
        [(200, 3), (404, 2)]
    """
    raise NotImplementedError


def parse_student_record(record: tuple) -> dict:
    """20. 数据解包与星号表达式

    给定记录 (name, date, score1, score2, ...)，解包出 name、date 和成绩列表 scores，
    返回字典：
        {
            "name": str,
            "date": str,
            "scores": list,
            "average": float  # 保留两位小数；若无成绩则为 0.0
        }

    示例:
        >>> parse_student_record(("Alice", "2026-12-14", 88, 92, 79, 95))
        {'name': 'Alice', 'date': '2026-12-14', 'scores': [88, 92, 79, 95], 'average': 88.5}
    """
    raise NotImplementedError
