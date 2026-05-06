from fastapi import APIRouter
from User import router as user_router
from Project import router as project_router
from Task import router as task_router

router = APIRouter()
router.include_router(user_router)
router.include_router(project_router)
router.include_router(task_router)

