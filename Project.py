from fastapi import APIRouter , Depends , HTTPException
from MongoDB import project_collection, serialize_project
from Auth import get_current_user
from Models import Project, ProjectResponse, User


router= APIRouter(prefix="/project", tags=["Project"])

@router.post("/", response_model=ProjectResponse)
async def create_project(
    data: Project,
    current_user: dict = Depends(get_current_user)
):
    if current_user["Role"] != "Admin":
        raise HTTPException(status_code=403, detail="Access denied")
    try:
        req_dict = data.model_dump()
        resp = project_collection.insert_one(req_dict)
        req_dict["_id"] = str(resp.inserted_id)
        return req_dict
    except Exception as e:
        print(e)
        raise HTTPException(status_code=500, detail=str(e))
    
@router.get("/", response_model=list[ProjectResponse])
def list_project(current_user: dict = Depends(get_current_user)):
    if current_user["Role"] != "Admin":
        projects = project_collection.find({"members": current_user["username"]})
    else:
        projects = project_collection.find()
    return [serialize_project(p) for p in projects]

