from fastapi import FastAPI
from typing import List
from Bananas import Banana

app = FastAPI()

bananas: List[Banana] = []

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.post("/Bananas")  
def adicionarBanana(item: Banana):  
    bananas.append(item)
    return item

@app.get("/Bananas")
def listarBananas():  
    return bananas   

@app.get("/Bananas/{index}")  
def obterBanana(index: int):  
    return bananas[index]

@app.put("/Bananas/{index}")  
def atualizarBanana(index: int, item: Banana):  
    bananas[index] = item
        
@app.delete("/Bananas/{index}")
def comerBanana(index: int):  
    banana_removida = bananas.pop(index)
    return banana_removida    