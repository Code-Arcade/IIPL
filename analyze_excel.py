import pandas as pd
import json

# Load the Excel file
excel_file = 'IIPL - CRM (Ap25-Ma26) (3).xlsx'
xl = pd.ExcelFile(excel_file)

print("=" * 80)
print("IIPL EXCEL FILE ANALYSIS")
print("=" * 80)

sheets_data = {}

for sheet_name in xl.sheet_names:
    print(f"\n\n{'='*80}")
    print(f"SHEET: {sheet_name}")
    print('='*80)
    
    # Read the sheet
    df = pd.read_excel(xl, sheet_name=sheet_name)
    
    print(f"\nTotal Rows: {len(df)}")
    print(f"Total Columns: {len(df.columns)}")
    print(f"\nColumn Names:")
    for i, col in enumerate(df.columns, 1):
        print(f"  {i}. {col}")
    
    print(f"\nFirst 3 rows of data:")
    print(df.head(3).to_string())
    
    print(f"\nData Types:")
    print(df.dtypes)
    
    print(f"\nBasic Statistics:")
    print(df.describe(include='all').to_string())
    
    # Store for JSON export
    sheets_data[sheet_name] = {
        'total_rows': len(df),
        'total_columns': len(df.columns),
        'columns': list(df.columns),
        'dtypes': {col: str(dtype) for col, dtype in df.dtypes.items()},
        'sample_data': df.head(10).to_dict('records')
    }

# Save analysis to JSON
with open('excel_analysis.json', 'w', encoding='utf-8') as f:
    json.dump(sheets_data, f, indent=2, default=str, ensure_ascii=False)

print("\n\n" + "="*80)
print("Analysis saved to excel_analysis.json")
print("="*80)
