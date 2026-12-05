"""数据访问层：从本地 JSON 读取患者就诊信息与超声图文报告。

后续如需接入数据库，只需替换本模块的函数实现，API 层无需改动。
"""

import json
from pathlib import Path
from typing import Any

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def _load_json(filename: str) -> Any:
    """读取 data 目录下的 JSON 文件。"""
    with (DATA_DIR / filename).open("r", encoding="utf-8") as f:
        return json.load(f)


def get_all_patients() -> list[dict]:
    """全部患者基本信息。"""
    return _load_json("patients.json")


def get_patient_by_id(patient_id: str) -> dict | None:
    """按 ID 查询患者完整就诊信息。"""
    return next((p for p in get_all_patients() if p["id"] == patient_id), None)


def search_patients(keyword: str) -> list[dict]:
    """按就诊号 / 科室 / 姓名模糊搜索。"""
    kw = keyword.strip().lower()
    if not kw:
        return get_all_patients()
    fields = ("patientNo", "department", "name")
    return [
        p
        for p in get_all_patients()
        if any(kw in str(p.get(field, "")).lower() for field in fields)
    ]


def get_patient_page(keyword: str, page: int, page_size: int) -> dict:
    """分页查询患者列表：先按条件过滤，再切片返回当前页。"""
    matched = search_patients(keyword)
    total = len(matched)
    start = (page - 1) * page_size
    return {
        "total": total,
        "list": matched[start : start + page_size],
        "page": page,
        "pageSize": page_size,
    }


def get_ultrasound_reports(patient_id: str) -> list[dict]:
    """按患者 ID 获取其全部超声图文报告。"""
    reports = _load_json("ultrasound_reports.json")
    return reports.get(patient_id, [])
