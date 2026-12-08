# 学生数据清洗工具

## 1. 项目简介

这是一个使用 Python 编写的学生数据清洗工具。

程序读取 CSV 格式的学生数据，对学生姓名、年龄和成绩进行检查，将有效记录筛选出来，并分别导出为 CSV 和 JSON 格式。

## 2. 项目功能

- 读取 CSV 格式的学生数据
- 检查学生姓名是否为空
- 检查年龄是否为有效整数，且在 15 到 23 之间
- 检查成绩是否为有效整数，且在 0 到 100 之间
- 统计有效记录和无效记录的数量
- 将有效记录导出为 CSV 文件
- 将有效记录导出为 JSON 文件

## 3. 文件结构

```text
student-data-cleaning/
├── .gitignore
├── README.md
├── clean_data.py
├── generate_data.py
├── read_csv.py
├── students.csv
├── write_csv.py
└── write_dict_csv.py
```

运行 `clean_data.py` 后，还会生成：

```text
cleaned_students.csv
cleaned_students.json
```

## 4. 运行方法

确保已经安装 Python 3，然后在项目目录中运行：

```bash
python clean_data.py
```

程序会读取当前目录下的 `students.csv`，并生成清洗后的 CSV 和 JSON 文件。

## 5. 数据清洗规则

| 字段 | 检查规则 |
|---|---|
| name | 不能为空 |
| age | 必须为整数，且在 15 到 23 之间 |
| score | 必须为整数，且在 0 到 100 之间 |

不符合上述规则的记录会被识别为无效记录，不会写入清洗后的输出文件。

## 6. 运行结果示例

```text
有效记录 95
无效记录 5
总记录 100
```

## 7. 使用技术

- Python
- csv 模块
- json 模块
- Local version: I am learning Git.
- Remote version: I am learning GitHub.
- This project is maintained with Git and GitHub.
