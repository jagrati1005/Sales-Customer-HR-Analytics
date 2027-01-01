import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.styles import Font, PatternFill, Alignment
d=pd.read_csv('data/supermarket_raw.csv')
d=d.drop_duplicates().dropna()
d['Date']=pd.to_datetime(d['Date'],format='%m/%d/%Y')
d['Month']=d['Date'].dt.strftime('%Y-%m')
d=d.drop(columns=['gross margin percentage','Time']).sort_values('Date')
wb=Workbook(); db=wb.active; db.title='Dashboard'
an=wb.create_sheet('Analysis'); ws=wb.create_sheet('Clean_Data')
ws.append(list(d.columns))
for r in d.itertuples(index=False): ws.append(list(r))
L={c:ws.cell(1,i+1).column_letter for i,c in enumerate(d.columns)}
N=len(d)+1
rng=lambda c:f"Clean_Data!${L[c]}$2:${L[c]}${N}"
for r in range(2,N+1): ws[f"{L['Date']}{r}"].number_format='dd-mmm-yy'
for c in L.values(): ws.column_dimensions[c].width=16
ws.freeze_panes='A2'; ws.auto_filter.ref=ws.dimensions
head=PatternFill('solid',fgColor='1F3864'); white=Font(name='Arial',bold=True,color='FFFFFF')
row=1; blocks={}
for key,title in [('Month','Monthly'),('Product line','Product line'),('City','City'),('Payment','Payment'),('Customer type','Customer type')]:
    an.append([title,'Sales','Gross income','Orders','Avg order value'])
    for c in an[row]: c.fill=head; c.font=white
    vals=sorted(d[key].unique()) if key=='Month' else list(d.groupby(key)['Total'].sum().sort_values(ascending=False).index)
    start=row+1
    for v in vals:
        row+=1
        an.append([v,f'=SUMIFS({rng("Total")},{rng(key)},A{row})',f'=SUMIFS({rng("gross income")},{rng(key)},A{row})',f'=COUNTIFS({rng(key)},A{row})',f'=IFERROR(B{row}/D{row},0)'])
        for i in (2,3,5): an.cell(row,i).number_format='#,##0'
    blocks[title]=(start-1,row); an.append([]); row+=2
for c,w in zip('ABCDE',[26,14,16,10,18]): an.column_dimensions[c].width=w
db['A1']='Supermarket Sales Dashboard (Jan-Mar 2019)'; db['A1'].font=Font(name='Arial',size=18,bold=True,color='1F3864')
kpi=[('Total Sales',f'=SUM({rng("Total")})','#,##0'),('Gross Income',f'=SUM({rng("gross income")})','#,##0'),('Orders',f'=COUNTA({rng("Invoice ID")})','#,##0'),('Avg Order Value','=A4/E4','#,##0.00'),('Avg Rating',f'=AVERAGE({rng("Rating")})','0.00')]
for i,(n,f,fmt) in enumerate(kpi):
    col=1+i*2; l=db.cell(3,col).column_letter; r=db.cell(3,col+1).column_letter
    for rr,v in ((3,n),(4,f)):
        db.merge_cells(f'{l}{rr}:{r}{rr}'); c=db[f'{l}{rr}']; c.value=v; c.alignment=Alignment(horizontal='center')
        c.fill=head; c.font=Font(name='Arial',bold=True,color='FFFFFF',size=11 if rr==3 else 18)
    db[f'{l}4'].number_format=fmt


for x in "ABCDEFGHIJKL": db.column_dimensions[x].width=12
for title,anchor,kind in [('Monthly','A6',LineChart),('Product line','G6',BarChart),('City','A22',BarChart),('Payment','G22',BarChart)]:
    a,b=blocks[title]; ch=kind(); ch.title='Monthly Sales Trend' if title=='Monthly' else f'Sales by {title}'
    ch.add_data(Reference(an,min_col=2,min_row=a,max_row=b),titles_from_data=True)
    ch.set_categories(Reference(an,min_col=1,min_row=a+1,max_row=b))
    ch.legend=None; ch.width=14; ch.height=7.5; ch.roundedCorners=False; ch.title.overlay=False
    ch.x_axis.delete=False; ch.y_axis.delete=False; ch.y_axis.scaling.min=0
    if title=='Monthly': ch.series[0].smooth=False
    if title=='Product line': ch.type='bar'; ch.x_axis.scaling.orientation='maxMin'
    db.add_chart(ch,anchor)
db.page_setup.orientation='landscape'; db.page_setup.fitToWidth=1; db.page_setup.fitToHeight=1; db.sheet_properties.pageSetUpPr.fitToPage=True
ins=wb.create_sheet('Insights',1); ins.column_dimensions['A'].width=110
for t in open('insights.txt').read().splitlines():
    ins.append([t]); ins.cell(ins.max_row,1).alignment=Alignment(wrap_text=True,vertical='top')
ins['A1'].font=Font(name='Arial',bold=True,size=14)
wb.save('Supermarket_Dashboard.xlsx')
for k in ['Month','Product line','City','Payment','Customer type','Gender']:
    print(d.groupby(k)[['Total']].sum().round(0).sort_values('Total',ascending=False))
print(d.Total.sum(),d['gross income'].sum(),len(d),d.Total.mean(),d.Rating.mean())
