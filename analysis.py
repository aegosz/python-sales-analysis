import pandas as pd
>>> df = pd.read_csv("C:/Users/ASUS/Desktop/Superstore Sales Dataset/Sample - Superstore.csv", encoding="latin-1")
>>> df.head()
   Row ID        Order ID  Order Date   Ship Date  ...     Sales Quantity Discount    Profit
0       1  CA-2016-152156   11/8/2016  11/11/2016  ...  261.9600        2     0.00   41.9136
1       2  CA-2016-152156   11/8/2016  11/11/2016  ...  731.9400        3     0.00  219.5820
2       3  CA-2016-138688   6/12/2016   6/16/2016  ...   14.6200        2     0.00    6.8714
3       4  US-2015-108966  10/11/2015  10/18/2015  ...  957.5775        5     0.45 -383.0310
4       5  US-2015-108966  10/11/2015  10/18/2015  ...   22.3680        2     0.20    2.5164

[5 rows x 21 columns]
>>> df.info()
<class 'pandas.DataFrame'>
RangeIndex: 9994 entries, 0 to 9993
Data columns (total 21 columns):
 #   Column         Non-Null Count  Dtype
---  ------         --------------  -----
 0   Row ID         9994 non-null   int64
 1   Order ID       9994 non-null   str
 2   Order Date     9994 non-null   str
 3   Ship Date      9994 non-null   str
 4   Ship Mode      9994 non-null   str
 5   Customer ID    9994 non-null   str
 6   Customer Name  9994 non-null   str
 7   Segment        9994 non-null   str
 8   Country        9994 non-null   str
 9   City           9994 non-null   str
 10  State          9994 non-null   str
 11  Postal Code    9994 non-null   int64
 12  Region         9994 non-null   str
 13  Product ID     9994 non-null   str
 14  Category       9994 non-null   str
 15  Sub-Category   9994 non-null   str
 16  Product Name   9994 non-null   str
 17  Sales          9994 non-null   float64
 18  Quantity       9994 non-null   int64
 19  Discount       9994 non-null   float64
 20  Profit         9994 non-null   float64
dtypes: float64(3), int64(3), str(15)
memory usage: 1.6 MB
>>> df.describe()
            Row ID   Postal Code         Sales     Quantity     Discount       Profit
count  9994.000000   9994.000000   9994.000000  9994.000000  9994.000000  9994.000000
mean   4997.500000  55190.379428    229.858001     3.789574     0.156203    28.656896
std    2885.163629  32063.693350    623.245101     2.225110     0.206452   234.260108
min       1.000000   1040.000000      0.444000     1.000000     0.000000 -6599.978000
25%    2499.250000  23223.000000     17.280000     2.000000     0.000000     1.728750
50%    4997.500000  56430.500000     54.490000     3.000000     0.200000     8.666500
75%    7495.750000  90008.000000    209.940000     5.000000     0.200000    29.364000
max    9994.000000  99301.000000  22638.480000    14.000000     0.800000  8399.976000
>>> df.isnull().sum()
Row ID           0
Order ID         0
Order Date       0
Ship Date        0
Ship Mode        0
Customer ID      0
Customer Name    0
Segment          0
Country          0
City             0
State            0
Postal Code      0
Region           0
Product ID       0
Category         0
Sub-Category     0
Product Name     0
Sales            0
Quantity         0
Discount         0
Profit           0
dtype: int64
>>> df.columns
Index(['Row ID', 'Order ID', 'Order Date', 'Ship Date', 'Ship Mode',
       'Customer ID', 'Customer Name', 'Segment', 'Country', 'City', 'State',
       'Postal Code', 'Region', 'Product ID', 'Category', 'Sub-Category',
       'Product Name', 'Sales', 'Quantity', 'Discount', 'Profit'],
      dtype='str')
>>> df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
Category
Technology         836154.0330
Furniture          741999.7953
Office Supplies    719047.0320
Name: Sales, dtype: float64
>>> df.groupby("Category")["Profit"].sum().sort_values(ascending=False)
Category
Technology         145454.9481
Office Supplies    122490.8008
Furniture           18451.2728
Name: Profit, dtype: float64
>>> df.groupby("Discount")["Profit"].mean().sort_values()
Discount
0.50   -310.703456
0.45   -226.646464
0.40   -111.927429
0.80   -101.796797
0.70    -95.874060
0.32    -88.560656
0.30    -45.679636
0.60    -43.077212
0.20     24.702572
0.15     27.288298
0.00     66.900292
0.10     96.055074
Name: Profit, dtype: float64
>>> import matplotlib.pyplot as plt
>>> df.groupby("Category")["Sales"].sum().plot(kind="bar")
<Axes: xlabel='Category'>
>>> plt.title("Sales by Category")
Text(0.5, 1.0, 'Sales by Category')
>>> plt.show()
>>> df.groupby("Category")["Profit"].sum().plot(kind="bar")
<Axes: xlabel='Category'>
>>> plt.title("Profit by Category")
Text(0.5, 1.0, 'Profit by Category')
>>> plt.show()
>>> df.plot(x="Discount", y="Profit", kind="scatter")
<Axes: xlabel='Discount', ylabel='Profit'>
>>> plt.title("Discount vs Profit")
Text(0.5, 1.0, 'Discount vs Profit')
>>> plt.show()