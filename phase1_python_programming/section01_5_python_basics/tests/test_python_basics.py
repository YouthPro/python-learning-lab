"""Section 1.5 单元测试（pytest）"""

import pytest
from exercises.python_basics import (
    clean_log_line,
    filter_data_files,
    mask_phone_number,
    format_student_score,
    normalize_words,
    flatten_nested_list,
    find_failing_scores,
    calculate_total_revenue,
    sort_student_scores,
    sliding_window_slices,
    count_words,
    group_by_department,
    merge_configs,
    analyze_active_users,
    filter_and_invert_dict,
    calc_total,
    check_user_ages,
    append_log,
    top_k_status_codes,
    parse_student_record,
)


# --- 模块一：字符串与文本处理 ---

def test_clean_log_line():
    raw = "  [ERROR] 2026-12-14 | user_id=42 | Timeout  "
    assert clean_log_line(raw) == ["[ERROR] 2026-12-14", "user_id=42", "Timeout"]
    assert clean_log_line("   ") == []
    assert clean_log_line("") == []
    assert clean_log_line("single_part") == ["single_part"]


def test_filter_data_files():
    files = ["a.py", "b.CSV", "c.txt", "d.json", "e.JSON", "f.csv.bak"]
    assert filter_data_files(files) == ["b.CSV", "d.json", "e.JSON"]
    assert filter_data_files([]) == []


def test_mask_phone_number():
    assert mask_phone_number("13812345678") == "138****5678"
    assert mask_phone_number("1381234567") == "Invalid"
    assert mask_phone_number("138123456789") == "Invalid"
    assert mask_phone_number("1381234abcd") == "Invalid"
    assert mask_phone_number("") == "Invalid"


def test_format_student_score():
    assert (
        format_student_score({"name": "Alice", "score": 95.678})
        == "学生 Alice 的最终得分：95.68 分"
    )
    assert (
        format_student_score({"name": "Bob", "score": 80})
        == "学生 Bob 的最终得分：80.00 分"
    )


def test_normalize_words():
    assert normalize_words("Hello, world! Hello Python...") == [
        "hello",
        "world",
        "hello",
        "python",
    ]
    assert normalize_words("Wait?! Really, yes.") == ["wait", "really", "yes"]
    assert normalize_words("   ") == []


# --- 模块二：列表、元组与推导式 ---

def test_flatten_nested_list():
    assert flatten_nested_list([[1, 2], [3, 4, 5], [], [6]]) == [1, 2, 3, 4, 5, 6]
    assert flatten_nested_list([[], []]) == []
    assert flatten_nested_list([]) == []


def test_find_failing_scores():
    assert find_failing_scores([55, 80, 42, 90]) == [(0, 55), (2, 42)]
    assert find_failing_scores([60, 75, 100]) == []
    assert find_failing_scores([59.5, 60.0]) == [(0, 59.5)]


def test_calculate_total_revenue():
    assert calculate_total_revenue([10.0, 25.5, 8.0], [3, 2, 5]) == pytest.approx(121.0)
    assert calculate_total_revenue([], []) == pytest.approx(0.0)


def test_sort_student_scores():
    data = [("Tom", 85), ("Bob", 92), ("Amy", 92), ("Dan", 70)]
    original_copy = list(data)
    result = sort_student_scores(data)
    assert result == [("Amy", 92), ("Bob", 92), ("Tom", 85), ("Dan", 70)]
    assert data == original_copy  # 不能修改原列表


def test_sliding_window_slices():
    assert sliding_window_slices([1, 2, 3, 4, 5], 3) == [
        [1, 2, 3],
        [2, 3, 4],
        [3, 4, 5],
    ]
    assert sliding_window_slices([1, 2, 3], 3) == [[1, 2, 3]]
    assert sliding_window_slices([1, 2], 3) == []
    assert sliding_window_slices([1, 2, 3], 0) == []


# --- 模块三：字典与集合 ---

def test_count_words():
    words = ["apple", "banana", "apple", "orange", "banana", "apple"]
    assert count_words(words) == {"apple": 3, "banana": 2, "orange": 1}
    assert count_words([]) == {}


def test_group_by_department():
    employees = [
        {"name": "A", "dept": "IT"},
        {"name": "B", "dept": "HR"},
        {"name": "C", "dept": "IT"},
    ]
    assert group_by_department(employees) == {"IT": ["A", "C"], "HR": ["B"]}
    assert group_by_department([]) == {}


def test_merge_configs():
    default = {"timeout": 30, "retries": 3, "debug": False}
    user = {"timeout": 10, "debug": True}
    merged = merge_configs(default, user)
    assert merged == {"timeout": 10, "retries": 3, "debug": True}
    assert default == {"timeout": 30, "retries": 3, "debug": False}
    assert user == {"timeout": 10, "debug": True}


def test_analyze_active_users():
    day1 = {"u1", "u2", "u3"}
    day2 = {"u2", "u3", "u4"}
    assert analyze_active_users(day1, day2) == {
        "retained": {"u2", "u3"},
        "new": {"u4"},
        "total": {"u1", "u2", "u3", "u4"},
    }


def test_filter_and_invert_dict():
    data = {"a": 1, "b": 15, "c": 8, "d": 20}
    assert filter_and_invert_dict(data) == {15: "b", 20: "d"}
    assert filter_and_invert_dict(data, threshold=15) == {20: "d"}
    assert filter_and_invert_dict({"a": 10}, threshold=10) == {}


# --- 模块四：函数特性与常用内置工具 ---

def test_calc_total():
    assert calc_total(10.5, 20, 9.5, discount=0.8) == 32.0
    assert calc_total(10, 20) == 30.0
    assert calc_total(1.111, 2.222, discount=1.0) == 3.33
    assert calc_total() == 0.0


def test_check_user_ages():
    assert check_user_ages([{"age": 20}, {"age": 17}, {"age": 25}]) == (False, True)
    assert check_user_ages([{"age": 18}, {"age": 30}]) == (True, False)
    assert check_user_ages([{"age": 12}, {"age": 15}]) == (False, True)
    assert check_user_ages([]) == (True, False)


def test_append_log():
    first = append_log("event_1")
    second = append_log("event_2")
    assert first == ["event_1"]
    assert second == ["event_2"]
    assert first is not second

    existing = ["init"]
    updated = append_log("next", existing)
    assert updated == ["init", "next"]


def test_top_k_status_codes():
    codes = [200, 404, 200, 500, 200, 404, 503]
    assert top_k_status_codes(codes, k=2) == [(200, 3), (404, 2)]
    assert top_k_status_codes(codes, k=1) == [(200, 3)]
    assert top_k_status_codes([], k=2) == []


def test_parse_student_record():
    record = ("Alice", "2026-12-14", 88, 92, 79, 95)
    assert parse_student_record(record) == {
        "name": "Alice",
        "date": "2026-12-14",
        "scores": [88, 92, 79, 95],
        "average": 88.5,
    }
    empty_scores = ("Bob", "2026-12-14")
    assert parse_student_record(empty_scores) == {
        "name": "Bob",
        "date": "2026-12-14",
        "scores": [],
        "average": 0.0,
    }
