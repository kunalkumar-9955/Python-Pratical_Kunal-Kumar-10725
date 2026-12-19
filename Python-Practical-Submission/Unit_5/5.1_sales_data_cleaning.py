# Name: Kunal Kumar | Roll No: RU-25-10725 | Unit: 5 | Question: 5.1
"""Sales DataFrame cleaning, alignment, filtering, and aggregation."""

import pandas as pd
import numpy as np
from pathlib import Path

def main():
    output_dir = Path(__file__).resolve().parent
    data = [
        ["O101","2026-01-01","North","Electronics","Mouse",2,500],
        ["O102","2026-01-02","South","Stationery","Notebook",10,50],
        ["O103","2026-01-03","East","Electronics","Keyboard",1,900],
        ["O104","2026-01-04","West","Lifestyle","Bottle",3,200],
        ["O105","2026-01-05","North","Stationery","Pen",20,10],
        ["O106","2026-01-06","South","Electronics","Headphones",2,1200],
        ["O107","2026-01-07","East","Lifestyle","Bag",1,700],
        ["O108","2026-01-08","West","Stationery","File",5,30],
        ["O109","2026-01-09","North","Electronics","Webcam",1,1500],
        ["O110","2026-01-10","South","Lifestyle","Lamp",2,600],
        ["O111","2026-01-11","East","Stationery","Marker",8,25],
        ["O112","2026-01-12","West","Electronics","Speaker",1,1100],
        ["O113","2026-01-13","North","Lifestyle","Mug",4,150],
        ["O114","2026-01-14","South","Stationery","Folder",6,40],
        ["O115","2026-01-15","East","Electronics","Monitor",1,8000],
    ]
    cols = ["Order_ID","Date","Region","Category","Product","Units_Sold","Unit_Price"]
    df = pd.DataFrame(data, columns=cols)
    df.loc[2,"Units_Sold"] = np.nan
    df.loc[7,"Region"] = np.nan
    df = pd.concat([df, df.iloc[[0,1]]], ignore_index=True)  # add two duplicates
    print("Initial shape:", df.shape)
    df = df.drop_duplicates()
    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
    units = df["Units_Sold"].rename("Units")
    prices = df["Unit_Price"].rename("Price")
    df["Total_Sales"] = units * prices  # Series arithmetic aligns by index
    print("\nloc (North region):\n", df.loc[df["Region"]=="North", ["Order_ID","Total_Sales"]])
    print("\niloc (first five rows):\n", df.iloc[:5,:])
    print("\nRegion summary:\n", df.groupby("Region")["Total_Sales"].agg(["sum","mean","count"]))
    print("\nCategory summary:\n", df.groupby("Category")["Total_Sales"].agg(["sum","mean","count"]))
    print("\nDescribe:\n", df.describe(include="all"))
    df.to_csv(output_dir / "cleaned_sales.csv", index=False)
    print("\nSaved cleaned_sales.csv")

if __name__ == "__main__":
    main()
