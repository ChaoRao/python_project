""" patient 领域模型：字段使用 camelCase，与前端 TS 类型保持一致。"""

from typing import Optional

from pydantic import BaseModel


class PatientInfo(BaseModel):
    id: str
    name: str
    gender: str
    age: int
    patientNo: str
    idCard: str
    phone: str
    department: str
    visitType: str
    visitDate: str
    status: str
    chiefComplaint: str
    presentIllness: str
    doctor: str
    bedNo: Optional[str] = None


class Diagnosis(BaseModel):
    id: str
    name: str
    icdCode: str
    type: str
    status: str
    diagnoseDate: str


class VitalSign(BaseModel):
    date: str
    temperature: float
    systolic: int
    diastolic: int
    heartRate: int
    respiratoryRate: int
    spo2: int


class LabResult(BaseModel):
    id: str
    name: str
    value: str
    unit: str
    referenceRange: str
    abnormal: bool
    date: str


class VisitRecord(BaseModel):
    id: str
    date: str
    department: str
    doctor: str
    type: str
    summary: str


class PatientVisitDetail(PatientInfo):
    diagnoses: list[Diagnosis]
    vitalSigns: list[VitalSign]
    labResults: list[LabResult]
    visitRecords: list[VisitRecord]


class PatientPageResult(BaseModel):
    """患者分页查询结果。"""

    total: int
    list: list[PatientInfo]
    page: int
    pageSize: int


class UltrasoundImage(BaseModel):
    id: str
    url: str
    caption: str


class UltrasoundReport(BaseModel):
    id: str
    reportNo: str
    examItem: str
    bodyPart: str
    examDate: str
    reportDate: str
    examDoctor: str
    reviewDoctor: str
    device: str
    findings: str
    conclusion: str
    images: list[UltrasoundImage]
