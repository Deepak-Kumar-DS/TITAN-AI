from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from app.services.data import load_data
from app.services.model import train,score
app=FastAPI(title='TITAN AI',version='1.0.0',description='Financial fraud and risk intelligence research platform')
app.mount('/static',StaticFiles(directory='app/static'),name='static')
class Transaction(BaseModel):
 amount:float=Field(gt=0); device_age_days:int=0; account_age_days:int=365; transactions_24h:int=1; distance_from_home_km:float=0; failed_logins_24h:int=0; is_international:int=0; merchant_category:str='grocery'; channel:str='card_present'
@app.get('/',response_class=HTMLResponse)
def home(): return open('app/static/index.html',encoding='utf-8').read()
@app.get('/api/summary')
def summary():
 d=load_data(120000); return {'transactions':len(d),'fraud_cases':int(d.label_fraud.sum()),'fraud_rate':round(float(d.label_fraud.mean()*100),2),'volume':round(float(d.amount.sum()),2),'avg_ticket':round(float(d.amount.mean()),2),'daily':d.assign(day=d.timestamp.dt.strftime('%Y-%m-%d')).groupby('day').agg(tx=('transaction_id','count'),fraud=('label_fraud','sum')).tail(14).reset_index().to_dict('records'),'categories':d.groupby('merchant_category').agg(count=('transaction_id','count'),fraud=('label_fraud','sum')).reset_index().to_dict('records')}
@app.post('/api/score')
def predict(t:Transaction): return score(t.model_dump())
@app.post('/api/train')
def retrain(): return train()
@app.get('/health')
def health(): return {'status':'ok','service':'TITAN AI'}
