"""患者就诊信息与超声图文报告接口。"""

from fastapi import APIRouter, HTTPException, Query

from app.models.patient import (
    PatientInfo,
    PatientPageResult,
    PatientVisitDetail,
    UltrasoundReport,
)
from app.services import patient_service

router = APIRouter(prefix="/api", tags=["患者就诊信息"])


@router.get("/patients", response_model=PatientPageResult, summary="患者列表（分页+查询）")
def list_patients(
    page: int = Query(1, ge=1, description="页码，从 1 开始"),
    pageSize: int = Query(5, ge=1, le=100, description="每页条数"),
    keyword: str = Query("", description="按就诊号 / 科室 / 姓名模糊查询"),
):
    return patient_service.get_patient_page(keyword, page, pageSize)


# 注意：/patients/search 必须声明在 /patients/{patient_id} 之前，
# 否则 "search" 会被当作 patient_id 匹配。
@router.get("/patients/search", response_model=list[PatientInfo], summary="搜索患者")
def search_patients(keyword: str = ""):
    return patient_service.search_patients(keyword)


@router.get("/patients/{patient_id}", response_model=PatientVisitDetail, summary="患者详情")
def get_patient(patient_id: str):
    detail = patient_service.get_patient_by_id(patient_id)
    if detail is None:
        raise HTTPException(status_code=404, detail="患者不存在")
    return detail


@router.get(
    "/patients/{patient_id}/ultrasound-reports",
    response_model=list[UltrasoundReport],
    summary="超声图文报告",
)
def get_ultrasound_reports(patient_id: str):
    return patient_service.get_ultrasound_reports(patient_id)
