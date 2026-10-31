import pandas as pd

# Check if files 5 and 6 are identical
f5 = pd.read_csv(r'C:\bengaluru_aviation_projecyt\datasets\opencity\61743e37-3596-43c6-9003-e71a01f9845f (1).csv')
f6 = pd.read_csv(r'C:\bengaluru_aviation_projecyt\datasets\opencity\61743e37-3596-43c6-9003-e71a01f9845f.csv')
print(f'Files 5 and 6 identical: {f5.equals(f6)}')

# Check if 36870515 is subset of bengaluru-2024-international
f3 = pd.read_csv(r'C:\bengaluru_aviation_projecyt\datasets\opencity\36870515-ec9b-4ef6-a711-df88329c1d1d.csv')
f8 = pd.read_csv(r'C:\bengaluru_aviation_projecyt\datasets\opencity\bengaluru-2024-international.csv')
print(f'36870515 (File 3) shape: {f3.shape}, Year: {f3["Year"].unique()}')
print(f'bengaluru-2024-intl (File 8) shape: {f8.shape}, Year: {f8["Year"].unique()}')
merged = f3.merge(f8, how='inner')
print(f'Rows in common between File3 and File8: {len(merged)}')

# Check 5a825c96 vs bengaluru-2024-international
f4 = pd.read_csv(r'C:\bengaluru_aviation_projecyt\datasets\opencity\5a825c96-aa8c-443e-b554-3ecccf175322.csv')
print(f'5a825c96 (File 4) shape: {f4.shape}, Year: {f4["Year"].unique()}')

# Check year ranges in city.csv for Bengaluru
city = pd.read_csv(r'C:\bengaluru_aviation_projecyt\datasets\github\city.csv', low_memory=False)
blr_city = city[(city['City1'].str.upper().str.contains('BENGALURU|BANGALORE', na=False)) | (city['City2'].str.upper().str.contains('BENGALURU|BANGALORE', na=False))]
print(f'city.csv Bengaluru rows: {len(blr_city)}, Years: {sorted(blr_city["Year"].unique())}')

# carrier.csv unique types and year range
carrier = pd.read_csv(r'C:\bengaluru_aviation_projecyt\datasets\github\carrier.csv')
print(f'carrier.csv Types: {carrier["Type"].unique().tolist()}')
print(f'carrier.csv Airlines count: {carrier["Airline"].nunique()}')
print(f'carrier.csv Years: {sorted(carrier["Year"].unique())}')

# Column overlap
all_files = {
    'carrier.csv': list(carrier.columns),
    'city.csv': list(city.columns),
    'bengaluru-2024-domestic': ['Year','Month','Origin','Dest','Pax From Origin','Pax To Origin','Freight From Origin','Frieght To Origin','Mail From Origin','Mail To Origin'],
    'bengaluru-2024-intl': ['Year','Quarter','Origin','Dest','Pax From Origin','Pax To Origin','Freight From Origin','Frieght To Origin'],
    'bengaluru-2025-domestic': ['Year','Month','Origin','Dest','Pax From Origin','Pax To Origin','Freight From Origin','Frieght To Origin','Mail From Origin','Mail To Origin'],
    'bengaluru-2025-intl': ['Year','Quarter','Origin','Dest','Pax From Origin','Pax To Origin','Freight From Origin','Frieght To Origin'],
}

print('\nColumn Overlap:')
keys = list(all_files.keys())
for i in range(len(keys)):
    for j in range(i+1, len(keys)):
        ci = set(c.lower() for c in all_files[keys[i]])
        cj = set(c.lower() for c in all_files[keys[j]])
        common = ci & cj
        if common:
            print(f'  {keys[i]} <-> {keys[j]}: {sorted(common)}')
