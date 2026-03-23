import pandas as pd
import io

df = pd.read_excel('c:/Users/HP/Desktop/customer/customer_segmentation_dataset.xlsx')
with open('c:/Users/HP/Desktop/customer/data_summary.txt', 'w', encoding='utf-8') as f:
    f.write("Columns:\n")
    f.write(str(list(df.columns)) + "\n\n")
    f.write("Info:\n")
    buffer = io.StringIO()
    df.info(buf=buffer)
    f.write(buffer.getvalue() + "\n\n")
    f.write("Head:\n")
    f.write(df.head().to_string() + "\n\n")
    f.write("Nulls:\n")
    f.write(df.isnull().sum().to_string() + "\n\n")
    f.write("Describe:\n")
    f.write(df.describe().to_string() + "\n\n")
