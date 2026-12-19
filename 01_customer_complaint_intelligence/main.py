"""Reproducible portfolio demo; all sample data are synthetic."""
from pathlib import Path
import numpy as np
import pandas as pd
from common import save
ROOT=Path(__file__).resolve().parent
rng=np.random.default_rng(42)
TITLE='AI Customer Complaint Intelligence'

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
themes={'Billing':['charged twice','wrong invoice','payment failed','unexpected fee'],'Delivery':['package late','missing parcel','delivery delayed','tracking unavailable'],'Support':['agent unresponsive','long wait','ticket unresolved','no reply'],'Product':['broken item','defective product','damaged goods','incorrect product']}
rows=[]
for i in range(360):
    cat=rng.choice(list(themes)); text=rng.choice(themes[cat]); sentiment=rng.choice(['negative','neutral','positive'],p=[.65,.22,.13])
    prefix={'negative':'very frustrated','neutral':'please check','positive':'thank you for resolving'}[sentiment]
    rows.append([i+1, f'2026-{rng.integers(1,7):02d}-01',rng.choice(['North','South','East','West']),prefix+' '+text,cat,round(float(rng.gamma(3,5)),1)])
df=pd.DataFrame(rows,columns=['ticket_id','month','region','message','actual_category','resolution_hours'])
df['message']=df.message.str.lower().str.strip()
train,test=train_test_split(df,test_size=.25,random_state=42,stratify=df.actual_category)
model=make_pipeline(TfidfVectorizer(ngram_range=(1,2)),LogisticRegression(max_iter=300))
model.fit(train.message,train.actual_category)
score=accuracy_score(test.actual_category,model.predict(test.message))
df['predicted_category']=model.predict(df.message)
df['sentiment']=df.message.map(lambda s:'Negative' if 'frustrated' in s else ('Positive' if 'thank you' in s else 'Neutral'))
save(ROOT,TITLE,'Synthetic support tickets • classification, sentiment and resolution trends',df,{'Tickets':len(df),'Holdout accuracy':f'{score:.1%}','Mean resolution':f'{df.resolution_hours.mean():.1f} h','Negative tickets':f'{(df.sentiment=="Negative").mean():.1%}'},[('Complaints by category',df.predicted_category.value_counts(),'bar','Tickets'),('Monthly complaint volume',df.groupby('month').size(),'line','Tickets')],['SELECT predicted_category, COUNT(*) AS tickets, AVG(resolution_hours) AS hours FROM records GROUP BY predicted_category','SELECT month, COUNT(*) AS tickets FROM records GROUP BY month ORDER BY month'],['Tickets = COUNTROWS(records)','Mean Resolution = AVERAGE(records[resolution_hours])','Negative Tickets = CALCULATE(COUNTROWS(records), records[sentiment] = "Negative")'])

