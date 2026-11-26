"""The Best Meal You Ever Had — entry for make.fun.

Writes one sentence to /output/entry.txt.
"""
import os

# The meal: street noodles at 2 AM in the rain — a plastic stool, chilli oil, and a cook who remembered my order.
TEXT = "The best meal I ever had was street noodles at 2 AM in the rain — plastic stool, chilli oil, and a cook who remembered my order."

def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

def main():
    write_entry()

if __name__ == "__main__":
    main()
