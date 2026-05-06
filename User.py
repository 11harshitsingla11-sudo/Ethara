from fastapi import APIRouter,HTTPException,Depends
from MongoDB import user_collection
from Models import User , Output_User
from Auth import hash_password
from fastapi.security import OAuth2PasswordRequestForm
from Auth import pwd_context,create_access_token

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/")
async def signup(User: User):
    data=User.model_dump()
    data["Password"]=hash_password(data["Password"])
    data["Role"]="member"
    user_collection.insert_one(data)
    return {"message": "User created successfully"}

@router.post("/login")
def Login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = user_collection.find_one({"username": form_data.username})
    
    if not user:
        raise HTTPException(status_code=400, detail="Invalid credentials")
    if not pwd_context.verify(form_data.password, user["Password"]):
        raise HTTPException(status_code=400, detail="Invalid credentials")
    
    token_data={"username": user["username"], "Role": user["Role"]}
    access_token=create_access_token(data=token_data)
    return {"access_token": access_token, "token_type": "bearer", "Role": user["Role"], "message": "Login successful"}

@router.get("/", response_model=list[Output_User])
async def list_users():
    
    data=list(user_collection.find())
    return data