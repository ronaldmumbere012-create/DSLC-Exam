import streamlit as st
import pandas as pd, numpy as np, joblib
from pathlib import Path
st.title('Treasury yield and interest-rate risk research prototype')
p=Path('outputs'); bundle=joblib.load(p/'AccessNos_recommended_model.pkl'); d=pd.read_csv(p/'AccessNos_clean.csv'); row=d.iloc[-1]; fs=bundle['features']; values={f:st.number_input(f,value=float(row[f]),format='%.5f') for f in fs}; y=st.number_input('Current 10-year yield (%)',value=float(row['10 Yr']))
if '10 Yr' in values: values['10 Yr']=y
change=0 if bundle['model'] is None else float(bundle['model'].predict(pd.DataFrame([values],columns=fs))[0]); st.metric('Forecast yield (%)',f'{y+change:.3f}'); st.caption('Model: '+bundle['name']); q=np.load(p/'error_interval.npy'); st.write('Approximate forecast interval',list(y+change+q)); coupon=st.slider('Coupon (%)',0.,10.,4.); years=st.slider('Remaining years',1,30,10); shock=st.slider('Yield shock (basis points)',-200,200,100)
def price(rate): return sum(100*coupon/200/(1+rate/200)**t for t in range(1,years*2+1))+100/(1+rate/200)**(years*2)
st.metric('Theoretical forecast price per $100',f'{price(y+change):.2f}'); st.metric('Scenario price change',f'{price(y+shock/100)-price(y):.2f}'); st.line_chart(d.set_index('Date')['10 Yr']); st.write('Review scenario losses against internal risk limits; validate inputs and seek human review. Not an observed bond price or investment recommendation.')
