from fastapi import APIRouter, Depends
from app.agents.graph import graph
from app.schemas.student import StudentInput, StudentOutput

router = APIRouter(prefix="/student", tags=["student-agent"])


@router.post("/recommend", response_model=StudentOutput)
async def get_recommendation(data: StudentInput):
    initial_state = data.model_dump()
    result = await graph.ainvoke(initial_state)
    return StudentOutput(**result)