from fastapi import FastAPI

from pydantic import BaseModel

app= FastAPI()  #obj of fastapi

user_db= {1: {"Name":"Rohit","Age":24,"City":"Pune"},
           2: {"Name":"Suresh","Age":25,"City":"Mumbai"},
           3: {"Name":"Mahesh","Age":26,"City":"Nagpur"}
           }


class User(BaseModel):
    Name:str
    Age:int
    City:str


@app.put("/user/{user_id}")

def user_update(user_id:int,user:User):
    if user_id in user_db:
        user_db[user_id]= user.dict()
        return {f"User Updated Successfully: {user_db[user_id]}"}
    else:
        return {f"User Not Found {user_db[user_id]}"}



@app.delete("/user/delete/{user_id}")
def delete_user(user_id:int):
    if user_id in user_db:
        del user_db[user_id]
        return {f"User Deleted Successfully: {user_db}"}
    else:
        return {f"User Not Found {user_db[user_id]}"}

