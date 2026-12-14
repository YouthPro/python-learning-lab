# Section 1.5: Python 基础语法与常用数据类型实战（20 题）

本模块用于衔接 **Section 1（LeetCode 算法）** 与 **Section 2（Python 工程化基础）**，重点训练日常开发与数据处理中最常使用的 Python 语法、内置函数与数据结构操作。

## 目录结构

```text
section01_5_python_basics/
├── README.md
├── exercises/
│   ├── __init__.py
│   └── python_basics.py      # 在这里完成 20 道函数实现
└── tests/
    ├── __init__.py
    └── test_python_basics.py # 对应的 pytest 单元测试
```

## 使用方式

1. 打开 `exercises/python_basics.py`，按每个函数的 docstring 要求替换 `raise NotImplementedError`。
2. 在本目录（`section01_5_python_basics/`）下运行单元测试：

```bash
# 运行全部 20 题测试
pytest -v

# 只运行某一道题的测试（例如第 1 题）
pytest -v -k "clean_log_line"
```

## 题目清单

### 模块一：字符串与文本处理（1-5）
1. `clean_log_line` — 日志行清洗与拆分
2. `filter_data_files` — 批量文件后缀校验
3. `mask_phone_number` — 敏感信息脱敏
4. `format_student_score` — 模板字符串动态填充
5. `normalize_words` — 词频标准化

### 模块二：列表、元组与推导式（6-10）
6. `flatten_nested_list` — 扁平化嵌套列表
7. `find_failing_scores` — 带索引的条件筛选
8. `calculate_total_revenue` — 双列表配对计算
9. `sort_student_scores` — 多条件自定义排序
10. `sliding_window_slices` — 滑动窗口切片

### 模块三：字典与集合（11-15）
11. `count_words` — 安全取值与默认值累加
12. `group_by_department` — 按属性分组
13. `merge_configs` — 字典合并与覆盖
14. `analyze_active_users` — 集合查重与差异分析
15. `filter_and_invert_dict` — 字典键值过滤与反转

### 模块四：函数特性与常用内置工具（16-20）
16. `calc_total` — 可变参数求和工具
17. `check_user_ages` — 全量与存在性校验
18. `append_log` — 避免可变默认参数陷阱
19. `top_k_status_codes` — 高频 Top-K 统计
20. `parse_student_record` — 数据解包与星号表达式
