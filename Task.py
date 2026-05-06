from fastapi import APIRouter , Depends , HTTPException
from MongoDB import task_collection, serialize_project
from Auth import get_current_user
from Models import Task, TaskResponse
from bson import ObjectId


router= APIRouter(prefix="/task", tags=["Task"])

@router.post("/", response_model=TaskResponse)
async def create_task(
    data: Task,
    current_user: dict = Depends(get_current_user)
):
    if current_user["Role"] != "Admin":
        raise HTTPException(status_code=403, detail="Access denied")
    try:
        req_dict = data.model_dump()
        resp = task_collection.insert_one(req_dict)
        req_dict["_id"] = str(resp.inserted_id)
        return req_dict
    except Exception as e:
        print(e)
        raise HTTPException(status_code=500, detail=str(e))
    
@router.get("/", response_model=list[TaskResponse])
def list_task(current_user: dict = Depends(get_current_user)):
    if current_user["Role"] != "Admin":
        tasks = task_collection.find({"assigned_to": current_user["username"]})
    else:
        tasks = task_collection.find()
    return [serialize_project(t) for t in tasks]


@router.put("/{task_id}", response_model=TaskResponse)
def update_task(task_id:str, data: Task, current_user: dict = Depends(get_current_user)):
    if current_user["Role"] != "Admin":
        raise HTTPException(status_code=403, detail="Access denied")
    try:
        req_dict = data.model_dump()
        task_collection.update_one(
            {"_id": ObjectId(task_id)},
            {"$set": req_dict}
        )
        
        req_dict["_id"] = task_id
        return req_dict
    except Exception as e:
        print(e)
        raise HTTPException(status_code=500, detail=str(e))
