import boto3
import matplotlib.pyplot as plt
import pandas as pd

BUCKET_NAME = "lab-763679488173-eu-north-1-an"
CSV_KEY = "data/exchange_rates_2022.csv"
PLOT_FILE = "uah_usd_eur_2022.png"
PLOT_KEY = f"plots/{PLOT_FILE}"

s3 = boto3.client("s3", region_name="eu-north-1")
obj = s3.get_object(Bucket=BUCKET_NAME, Key=CSV_KEY)
df = pd.read_csv(obj["Body"])

df["date"] = pd.to_datetime(df["date"], format="%d.%m.%Y")
df["rate_uah"] = pd.to_numeric(df["rate_uah"], errors="coerce")
df_2022 = df[df["date"].dt.year == 2022]

plt.figure(figsize=(11, 5))
for code, label in [("USD", "US Dollar (USD)"), ("EUR", "Euro (EUR)")]:
    sub = df_2022[df_2022["currency_code"] == code].sort_values("date")
    plt.plot(sub["date"], sub["rate_uah"], label=label)

plt.title("UAH Exchange Rate to USD and EUR (2022)")
plt.xlabel("Date")
plt.ylabel("Rate, UAH")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(PLOT_FILE, dpi=150)
plt.show()

s3.upload_file(PLOT_FILE, BUCKET_NAME, PLOT_KEY)
print(f"Plot uploaded to s3://{BUCKET_NAME}/{PLOT_KEY}")