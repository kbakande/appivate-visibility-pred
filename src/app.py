import fastapi import FastAPI
from back import utils 
import json 

app = FastAPI()

@app.get('/prediction/{parametres}')
def ex_model(parametres):
    response = utils.dummy_model(parametres) 
    return json.dumps({'response': response}) 










