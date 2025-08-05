import pandas as pd
from fastapi import FastAPI,HTTPException,Header

app =FastAPI()
password ='minggu3'

#end point => membuka halaman utama
@app.get('/') # url
def getMain():
    return{
        "messege" : "welcome"
    }
# end poin 2 => menampilkan data dari csv
@app.get('/detail')
def getDetail():
    df = pd.read_csv('data.csv')

    
    return{
        "messege" : "this is detail",
        "data" : df.to_dict()
    }
# endpoin3 => menampilkan data specific sesuai dengan filter
#path-parameter =>sebuat onput data yang bisa dimasukan kedalam url
'''
@app.get('/detail/{id}')
def getDataById(id : int):
    df = pd.read_csv('data.csv')
    #filter
    result = df.query(f"id == {id}")
    #cek apakah hasil filter ada isinya
    # ada=> sucsess ,gaada => erorr
    if result.empty:
        #kasih eror
        raise HTTPException(status_code=404, detail="data tidak ditemukan")
    #delete => exclud id yang ada diparameter
    df= df.query(f"id =! {id}")
    #update dataset csc
    df.to_csv('data.csv',index=False)
    return{
        'data': result.to_dict(orient="records")
    }
'''
@app.delete("/detail/{id}")
def deleteDataById(id: int, api_key: str = Header):
    # check api_key
    #benar =>,salah =. error
    if api_key == None or api_key != password:
         #error
        raise HTTPException(status_code=404, detail="Data tidak ditemukan!")
    df = pd.read_csv('data.csv')

     #filter
    result = df.query(f"id =={id}")

    #cek apakah hasil filter ada isinya
    #ada -> lanjut, gaada -> error
    if result.empty :
        #error
        raise HTTPException(status_code=404, detail="Data tidak ditemukan!")

    # delete -> exclude id yang ada di parameter
    df = df.query(f"id !={id}")

    #update dataset -> replace dataset yg lama dengan yg baru
    df.to_csv('data.csv',index=False)

    return {
        "message" : "Data berhasil dihapus!"
    }

