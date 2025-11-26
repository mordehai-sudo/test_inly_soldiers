import csv
import io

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
async def assign_with_csv(file: UploadFile = File(...)):
    contents = await file.read()
    decoded_data = contents.decode("utf-8")
    csv_reader = csv.DictReader(io.StringIO(decoded_data))
    data = list(csv_reader)
    scv_f = csv.writer(data)
    for item in data:
        scv_f.writerow(item)
    return {"filename":file.filename,"data:": scv_f}








@app.post('/initializeScheme')
def initialize_scheme():
    return "create db and table"


@app.post('/release')
def release():
    return "release"

@app.post('/appendWithCsv')
def append_with_csv():
    return "appendWithCsv"