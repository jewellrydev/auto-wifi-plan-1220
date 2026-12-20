import os

LINE = "When the Wi-Fi dies completely, I promote the houseplant to IT, hand it the router and a tiny clipboard, and accept being fired by a fern for asking if it's plugged in."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE + "\n")
print(LINE)
print(len(LINE))
