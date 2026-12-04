from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import requests

API_URL = "https://jsonplaceholder.typicode.com/posts"
OUTPUT_DIR = Path("output")


def fetch_posts() -> pd.DataFrame:
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    return pd.DataFrame(response.json())


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)

    # Step 1: fetch data from the API
    df = fetch_posts()

    # Step 2: transform with pandas
    df["title_length"] = df["title"].str.len()
    posts_per_user = df.groupby("userId").size()

    # Step 3: save the cleaned data
    df.to_csv(OUTPUT_DIR / "posts.csv", index=False)

    # Step 4: plot and save the chart
    ax = posts_per_user.plot(kind="bar", title="Posts per user")
    ax.set_xlabel("User ID")
    ax.set_ylabel("Posts")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "posts_per_user.png")
    print(df.head())
    print(f"Saved results to {OUTPUT_DIR.resolve()}")


if __name__ == "__main__":
    main()
