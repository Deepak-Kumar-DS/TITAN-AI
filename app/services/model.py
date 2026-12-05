from pathlib import Path
import joblib
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import HistGradientBoostingClassifier, IsolationForest
from sklearn.metrics import roc_auc_score, precision_recall_fscore_support
from sklearn.model_selection import train_test_split
from .data import load_data
BASE=Path(__file__).resolve().parents[2]
FEATURES=['amount','device_age_days','account_age_days','transactions_24h','distance_from_home_km','failed_logins_24h','is_international','merchant_category','channel']
NUM=['amount','device_age_days','account_age_days','transactions_24h','distance_from_home_km','failed_logins_24h','is_international']
CAT=['merchant_category','channel']
def train():
    df=load_data(120000); X=df[FEATURES]; y=df.label_fraud
    pre=ColumnTransformer([('num',Pipeline([('impute',SimpleImputer(strategy='median')),('scale',StandardScaler())]),NUM),('cat',Pipeline([('impute',SimpleImputer(strategy='most_frequent')),('onehot',OneHotEncoder(handle_unknown='ignore'))]),CAT)])
    pipe=Pipeline([('prep',pre),('model',HistGradientBoostingClassifier(max_iter=160,max_leaf_nodes=20,learning_rate=.09,random_state=42))])
    Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.22,random_state=42,stratify=y)
    pipe.fit(Xtr,ytr); prob=pipe.predict_proba(Xte)[:,1]; pred=(prob>=.35).astype(int)
    p,r,f,_=precision_recall_fscore_support(yte,pred,average='binary',zero_division=0)
    metrics={'roc_auc':float(roc_auc_score(yte,prob)),'precision_at_035':float(p),'recall_at_035':float(r),'f1_at_035':float(f),'test_rows':len(yte)}
    out=BASE/'data/processed'; out.mkdir(exist_ok=True); joblib.dump(pipe,out/'fraud_model.joblib'); (out/'metrics.json').write_text(__import__('json').dumps(metrics,indent=2))
    return metrics

def score(payload):
    model_path=BASE/'data/processed/fraud_model.joblib'
    if not model_path.exists(): train()
    import pandas as pd
    import numpy as np
    model=joblib.load(model_path); row={k:payload.get(k,0) for k in FEATURES}; X=pd.DataFrame([row]); score=float(model.predict_proba(X)[0,1])
    reasons=[]
    if row['amount']>1000: reasons.append('High transaction amount')
    if row['distance_from_home_km']>100: reasons.append('Unusual distance from home')
    if row['transactions_24h']>8: reasons.append('High transaction velocity')
    if row['failed_logins_24h']>2: reasons.append('Repeated failed logins')
    if row['is_international']: reasons.append('International transaction')
    return {'risk_score':round(score,4),'risk_band':'HIGH' if score>=.65 else 'REVIEW' if score>=.35 else 'LOW','reasons':reasons or ['No major rule-based indicators'],'model':'HistGradientBoostingClassifier'}
