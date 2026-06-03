from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
import os

app = FastAPI()

FILE_NAME = "courses.json"

# POST 요청의 데이터를 검증할 Pydantic 모델 구조
class Course(BaseModel):
    course_name: str
    year: str
    semester: str
    grade: str

def read_courses():
    """JSON 파일에서 수강기록을 읽어오는 함수"""
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        return json.load(f)

def write_courses(data):
    """수강기록 리스트를 JSON 파일에 저장하는 함수"""
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

@app.get("/courses")
def get_courses():
    """(1) GET 요청: 전체 수강기록 반환"""
    return read_courses()

@app.post("/courses")
def add_course(course: Course):
    """(2) POST 요청: 새로운 수강기록 추가"""
    try:
        # 1. 기존 데이터 읽기
        courses = read_courses()
        
        # 2. 새 데이터 추가 (Pydantic 모델을 딕셔너리로 변환)
        new_course = course.dict()
        courses.append(new_course)
        
        # 3. 파일에 다시 덮어쓰기
        write_courses(courses)
        
        return {"message": "새로운 과목이 추가되었습니다.", "data": new_course}
    
    except Exception as e:
        # 예기치 못한 서버 내부 오류 발생 시 서버가 죽지 않고 에러 메시지 반환
        raise HTTPException(status_code=500, detail="서버 내부 오류가 발생했습니다.")