import pandas as pd

city = pd.read_csv(r'C:\bengaluru_aviation_projecyt\datasets\github\city.csv', low_memory=False)
blr = city[(city['City1'].str.upper()=='BENGALURU') | (city['City2'].str.upper()=='BENGALURU')]
blr_2022_25 = blr[blr['Year'].between(2022,2025)]
print('=== city.csv Bengaluru 2022-2025 ===')
print('Total rows:', len(blr_2022_25))
print('Year breakdown:')
print(blr_2022_25.groupby('Year').size())
print('Months per year:')
print(blr_2022_25.groupby('Year')['Month'].nunique())

c1 = blr_2022_25[blr_2022_25['City1']=='BENGALURU']
c2 = blr_2022_25[blr_2022_25['City2']=='BENGALURU']
print('\nCity1=BENGALURU:', len(c1), 'rows')
print('City2=BENGALURU:', len(c2), 'rows')
print('\nSample City1=BENGALURU:')
print(c1.head(3).to_string(index=False))
print('\nSample City2=BENGALURU:')
print(c2.head(3).to_string(index=False))

c1_2022 = c1[c1['Year']==2022]
print('\n2022 unique destinations (City1=BLR):', c1_2022['City2'].nunique())
print('2023 unique destinations (City1=BLR):', c1[c1['Year']==2023]['City2'].nunique())

oc24 = pd.read_csv(r'C:\bengaluru_aviation_projecyt\datasets\opencity\bengaluru-2024-domestic.csv')
print('OpenCity 2024 domestic unique destinations:', oc24['Dest'].nunique())

# Cross-check BLR->DELHI in both sources for 2024
delhi_city = c1[(c1['Year']==2024) & (c1['City2']=='DELHI')]
print('\ncity.csv BLR->DELHI 2024 (City1=BLR):')
print(delhi_city[['Year','Month','PaxToCity2','PaxFromCity2']].head(6).to_string(index=False))

delhi_oc = oc24[oc24['Dest']=='DELHI']
print('\nOpenCity BLR->DELHI 2024:')
print(delhi_oc[['Year','Month','Pax From Origin','Pax To Origin']].head(6).to_string(index=False))

# Check if City1=BLR PaxToCity2 matches OpenCity Pax From Origin
print('\n=== COLUMN MAPPING VALIDATION ===')
for m in [1,2,3]:
    cv = delhi_city[delhi_city['Month']==m]
    ov = delhi_oc[delhi_oc['Month']==m]
    if len(cv)>0 and len(ov)>0:
        print(f'Month {m}: city.csv PaxToCity2={cv.iloc[0]["PaxToCity2"]}, OpenCity PaxFromOrigin={ov.iloc[0]["Pax From Origin"]}')
        print(f'         city.csv PaxFromCity2={cv.iloc[0]["PaxFromCity2"]}, OpenCity PaxToOrigin={ov.iloc[0]["Pax To Origin"]}')

# Check international overlap
print('\n=== INTERNATIONAL DATA CHECK ===')
intl_cities_in_city = blr_2022_25[~blr_2022_25['City2'].isin(['DELHI','MUMBAI','CHENNAI','KOLKATA','HYDERABAD','PUNE','GOA','AHMEDABAD'])]
print('Are there international cities in city.csv?')
print('Sample non-major-domestic cities:', intl_cities_in_city['City2'].unique()[:20].tolist())

# OpenCity intl destinations
oc_intl_22 = pd.read_csv(r'C:\bengaluru_aviation_projecyt\datasets\opencity\61743e37-3596-43c6-9003-e71a01f9845f (1).csv')
print('\nOpenCity 2022 intl destinations:', sorted(oc_intl_22['Dest'].unique().tolist()))
