from sklearn.datasets import load_iris
import pandas as pd
import os

def run():
    os.makedirs("data", exist_ok=True)
    iris = load_iris()
    df = pd.DataFrame(iris.data, columns=iris.feature_names)
    df["target"] = iris.target
    df.to_csv("data/iris.csv", index=False)
    print(f"Saved {len(df)} rows -> data/iris.csv")

if __name__ == "__main__":
    run()
