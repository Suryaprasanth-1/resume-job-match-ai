from fastapi import FastAPI
app=FastAPI()
@app.post('/match')
def m(): return {'score':0.5}
