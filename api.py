import csv

from fastapi import FastAPI, UploadFile,File

app = FastAPI()


@app.get('/space')
def space():
    return "hello from space test server"




@app.get('/waitingList')
def waiting_list():
    return "hello from waitingList test server"

@app.get('/search/{soldier_id}')
def space(soldier_id:int):
    return f"hello from search test server soldier_id : {soldier_id}"


@app.post('/assignWithCsv')
def assign_with_csv(file: UploadFile = File(...)):
    data = []
    with open(file.filename,encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            key = row['name']
            data[key] = row
    return data


@app.