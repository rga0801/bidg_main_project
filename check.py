import pandas as pd

watchlist_df = pd.read_csv("watchlist.csv")
print(watchlist_df)
print()

watchlist_df.columns = [c.strip().lower()
                        for c in watchlist_df.columns]
print(watchlist_df)
print()

codes = watchlist_df["code"].tolist()
print(codes)
print()

dict(zip(watchlist_df["code"], watchlist_df["name"]))
print(codes)
print()

import pandas as pd
import matplotlib.pyplot as plt

watchlist_df = pd.read_csv("watchlist.csv")
print(watchlist_df["code"].tolist())
print()

watchlist_df = pd.read_csv("watchlist.csv", dtype={"code": str})
print(watchlist_df["code"].tolist())