from pathlib import Path
from argparse import ArgumentParser
from common import asset,chart,output,read,facts
ROOT=Path(__file__).resolve().parent
SOURCE='https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/expenditure/datasets/familyspendingworkbook3expenditurebyregion'
URL='https://www.ons.gov.uk/file?uri=%2Fpeoplepopulationandcommunity%2Fpersonalandhouseholdfinances%2Fexpenditure%2Fdatasets%2Ffamilyspendingworkbook3expenditurebyregion%2Ffye2025%2Fworkbook3expenditurebyregion.xlsx'
SHA='c1fcfdb12c7f2682d080fad33219815f16009212e6ec61b4012d982626bb2ef7'
def extract(p):
    from openpyxl import load_workbook
    sheet=list(load_workbook(p,read_only=True,data_only=True)['A33'].values)
    assert 'ending 2023' in sheet[2][0] and 'ending 2025' in sheet[2][0]
    labels={23:'food',29:'housing_food_power',35:'transport',54:'total'}
    assert [sheet[i][0] for i in labels]==['1','4','7','Total expenditure']
    assert sheet[53][0] is None
    rows=[]
    for i,code in enumerate(sheet[9]):
        if not code:continue
        area=' '.join(str(sheet[j][i]).strip() for j in (5,6,7) if sheet[j][i])
        d={dest:float(sheet[src][i]) for src,dest in labels.items()}
        h=d.pop('housing_food_power');f=d.pop('food');t=d.pop('transport');tot=d.pop('total')
        rows.append(dict(code=code,area=area,sample_households=int(sheet[13][i].replace(',','')),food_gbp=f,housing_fuel_power_gbp=h,transport_gbp=t,total_gbp=tot,selected_share_pct=round(100*(f+h+t)/tot,2),impact_uniform_10pct_gbp=round(.1*(f+h+t),2)))
    return rows
def validate(rows):
    assert len(rows)==14 and len({r['code'] for r in rows})==14
    assert sum(r['code'].startswith('E12') for r in rows)==9
    for r in rows:
        parts=sum(float(r[k]) for k in ['food_gbp','housing_fuel_power_gbp','transport_gbp'])
        assert 0<parts<float(r['total_gbp'])
        assert abs(float(r['impact_uniform_10pct_gbp'])-0.1*parts)<.011
def main():
    ap=ArgumentParser();ap.add_argument('--refresh',action='store_true');ap.add_argument('--extract',action='store_true');a=ap.parse_args()
    if a.extract or a.refresh:output(ROOT/'data.csv',extract(asset(ROOT,'source.xlsx',URL,SHA,a.refresh)))
    rows=read(ROOT/'data.csv');validate(rows)
    uk=next(r for r in rows if r['code']=='K02000001');regional=[r for r in rows if r['code'] not in ('K02000001','E92000001')]
    facts(ROOT,dict(rows=len(rows),uk=uk,highest_observed_spend=max(regional,key=lambda r:float(r['total_gbp'])),lowest_observed_spend=min(regional,key=lambda r:float(r['total_gbp']))))
    chart(ROOT,'Regional household spending & cost exposure','UK regions and devolved nations · pooled FYE 2023 to FYE 2025 · £ per household per week','Exposure scenario applies an identical 10% price shock to published food, housing/fuel/power, and transport spending with quantities held fixed. Observed spending reflects household size, tenure, preferences, and incomes, not just price levels. The housing group excludes mortgage interest, council tax and Northern Ireland rates. This is not regional CPI or a forecast.',sorted(rows,key=lambda r:float(r['total_gbp']),reverse=True),[('area','Area'),('food_gbp','Food £'),('housing_fuel_power_gbp','Housing, fuel & power £'),('transport_gbp','Transport £'),('total_gbp','Total £'),('selected_share_pct','3 groups / total (%)'),('impact_uniform_10pct_gbp','Illustrative shock (£/week)')],[('ONS Family Spending workbook A33',SOURCE)],f"UK observed total: £{float(uk['total_gbp']):,.2f} per week; illustrative uniform shock: +£{float(uk['impact_uniform_10pct_gbp']):,.2f}.")
if __name__=='__main__':main()
