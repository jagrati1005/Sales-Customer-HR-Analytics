import pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
r=pd.read_csv('data/superstore_raw.csv',encoding_errors='replace')
d=r.drop_duplicates().dropna(subset=['Sales','Order Date','Customer ID']).copy()
for c in ['Order Date','Ship Date']: d[c]=pd.to_datetime(d[c])
d['Year']=d['Order Date'].dt.year
d.to_csv('data/superstore_clean.csv',index=False)
print('raw',len(r),'clean',len(d))
def bar(s,name,title,kind='bar'):
    ax=s.plot(kind=kind,figsize=(8,4.5),title=title); ax.set_xlabel(ax.get_xlabel()); plt.tight_layout(); plt.savefig(f'charts/{name}.png',dpi=120); plt.close()
bar(d.groupby('Year')[['Sales','Profit']].sum(),'01_yearly','Sales and profit by year')
bar(d.groupby(d['Order Date'].dt.month).Sales.sum(),'02_seasonality','Sales by calendar month')
bar(d.groupby('Sub-Category').Profit.sum().sort_values(),'03_subcategory','Profit by sub-category','barh')
bar(d.groupby('Discount').Profit.mean(),'04_discount','Average profit per line by discount')
bar(d.groupby('Region')[['Sales','Profit']].sum(),'05_region','Region performance')
bar(d.groupby('Segment')[['Sales','Profit']].sum(),'06_segment','Segment performance')
# RFM customer segmentation
ref=d['Order Date'].max()+pd.Timedelta(days=1)
m=d.groupby('Customer ID').agg(Recency=('Order Date',lambda x:(ref-x.max()).days),Frequency=('Order ID','nunique'),Monetary=('Sales','sum'))
for col,lab in [('Recency',[4,3,2,1]),('Frequency',[1,2,3,4]),('Monetary',[1,2,3,4])]:
    m[col[0]]=pd.qcut(m[col].rank(method='first'),4,labels=lab).astype(int)
m['Group']=m.apply(lambda x:'Champions' if x.R>=3 and x.F>=3 and x.M>=3 else 'At risk (valuable)' if x.R<=2 and x.M>=3 else 'Other recent' if x.R>=3 else 'Regular / others' if x.F>=3 else 'Low engagement',axis=1)
m.to_csv('data/rfm_customers.csv')
g=m.groupby('Group').agg(Customers=('Monetary','size'),Sales=('Monetary','sum')).round(0)
bar(g.Sales.sort_values(),'07_rfm','Sales by customer group (RFM)','barh')
print(g); print('repeat',(m.Frequency>1).mean())
c=m.Monetary.sort_values(ascending=False);print('top20',c.head(int(len(c)*.2)).sum()/c.sum())
x=d[d.Discount>0.2];print('disc>20',len(x),x.Profit.sum(),d[d.Discount<=0.2].Profit.sum())
print(d.Sales.sum(),d.Profit.sum(),d.groupby('Year')[['Sales','Profit']].sum(),d.Profit.sum()/d.Sales.sum())
