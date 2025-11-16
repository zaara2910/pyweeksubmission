from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

app=FastAPI()

class Todo(BaseModel):
    id: int
    task: str 
    completed: bool = False

    

todos = [
    Todo(id=1, task="clean the bed", completed= False),
    Todo(id=2, task="Complete ALC assignment", completed= False),
    Todo(id=3, task="make dinner", completed= False)
]

@app.post("/todos")
def create_todo(task: str):
    new_id = len(todos) + 1
 
    new_todo = Todo(id= new_id, task =task, completed= False)
    todos.append(new_todo)
    return new_todo

#reading all todos
@app.get("/todos")
def view_todos():
    return todos

@app.get("/todos/{todo_id}")
def get_one_todo(todo_id: int):
    for todo in todos: #1-3
        if todo.id== todo_id:
            return todo
    raise HTTPException(status_code=404,detail="todo id not found")
@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, updated_todo: Todo):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            todos[index] = updated_todo
            return updated_todo
    raise HTTPException(status_code=404,detail="todo id not found")

def get_one_todo(todo_id: int):
    todo = find_todo(todo_id)
    if todo is None:
        raise HTTPException(status_code=404, detail="todo not found")
    return todo

# delete a task
#Qodo Gen: Test this function
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            deleted_todo = todos.pop(index)
            return {"message:" "todo deleted successfully"}
    raise HTTPException(staus_code= 404, detail =" todo not found")