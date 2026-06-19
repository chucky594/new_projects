from fastapi import FastAPI 
#Initialize the app
app = FastAPI()

items = [
    {"id":1, "name":"Item One"},
    {"id":2, "name":"Item Two"},
    {"id":3, "name":"Item Three"}
]

@app.get("/health")
def healt_check():
    return {"status":"ok"}

@app.get("/items")
def get_items():
    return items 

@app.get("/items/{item_id}")
def get_item(item_id: int): 
    for item in items:
        if item["id"] == item_id:
            return item 
        
    return {"Error": "Item not found"}
    