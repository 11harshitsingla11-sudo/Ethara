from pydantic import BaseModel,Field
from datetime import datetime
from typing import Optional

class User(BaseModel):
    Name : str
    username : str
    Password : str

class Output_User(BaseModel):
    Name : str
    username : str
    Role : str="User"

class Project(BaseModel):
    title: str
    description: Optional[str] = ""

class ProjectResponse(Project):
    id: str = Field(alias="_id")

    class Config:
        populate_by_name = True

class Task(BaseModel):
    Project_id : str
    title:str
    description:str
    status:str
    assigned_to:str
    created_at:datetime = Field(default_factory=datetime.utcnow)
    due_date:Optional[datetime] = None

class TaskResponse(Task):
    id: str = Field(alias="_id")

    class Config:
        populate_by_name = True

        
    