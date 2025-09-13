import psycopg2
from collections import Counter
import random

# ================== STEP 1: Raw Colors From HTML ==================
colors_raw = [
    "GREEN, YELLOW, GREEN, BROWN, BLUE, PINK, BLUE, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, GREEN",
    "ARSH, BROWN, GREEN, BROWN, BLUE, BLUE, BLEW, PINK, PINK, ORANGE, ORANGE, RED, WHITE, BLUE, WHITE, WHITE, BLUE, BLUE, BLUE",
    "GREEN, YELLOW, GREEN, BROWN, BLUE, PINK, RED, YELLOW, ORANGE, RED, ORANGE, RED, BLUE, BLUE, WHITE, BLUE, BLUE, WHITE, WHITE",
    "BLUE, BLUE, GREEN, WHITE, BLUE, BROWN, PINK, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, GREEN",
    "GREEN, WHITE, GREEN, BROWN, BLUE, BLUE, BLACK, WHITE, ORANGE, RED, RED, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, WHITE"
]

# ================== STEP 2: Clean and Count ==================
all_colors = []

for row in colors_raw:
    split_colors = [c.strip().upper() for c in row.split(",")]
    all_colors.extend(split_colors)

# Fix spelling mistakes
all_colors = ["BLUE" if c == "BLEW" else c for c in all_colors]
all_colors = ["ASH" if c == "ARSH" else c for c in all_colors]

# Count frequencies
color_count = Counter(all_colors)

print("\n=== Colors and Frequencies ===")
for color, freq in color_count.items():
    print(color, ":", freq)

# ================== STEP 3: Solve the Questions ==================

# Mean color (take average position)
all_sorted = sorted(all_colors)
mean_index = len(all_sorted) // 2
mean_color = all_sorted[mean_index]

# Mode (most frequent color)
mode_color = color_count.most_common(1)[0][0]

# Median (middle color after sorting)
if len(all_sorted) % 2 == 0:
    median_color = all_sorted[len(all_sorted)//2]
else:
    median_color = all_sorted[len(all_sorted)//2]

# Variance of frequencies
frequencies = list(color_count.values())
mean_freq = sum(frequencies) / len(frequencies)
variance = sum((f - mean_freq) ** 2 for f in frequencies) / len(frequencies)

# Probability of Red
prob_red = color_count["RED"] / len(all_colors)

print("\n=== Answers ===")
print("Mean color:", mean_color)
print("Most worn color (Mode):", mode_color)
print("Median color:", median_color)
print("Variance of colors:", variance)
print("Probability of RED:", prob_red)

# ================== STEP 4: Save to PostgreSQL ==================
try:
    conn = psycopg2.connect(
        host="localhost",
        port="5432",
        database="bincom_db",
        user="bincom_user",
        password="Bincom123"
    )

    cur = conn.cursor()

    # Create table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS colors_frequency (
            id SERIAL PRIMARY KEY,
            color VARCHAR(50),
            frequency INT
        )
    """)

    # Clear old records (to avoid duplicates each run)
    cur.execute("DELETE FROM colors_frequency")

    # Insert fresh data
    for color, freq in color_count.items():
        cur.execute("INSERT INTO colors_frequency (color, frequency) VALUES (%s, %s)", (color, freq))

    conn.commit()
    print("\n✅ Data saved to PostgreSQL!")

except Exception as e:
    print("Database error:", e)

finally:
    if 'conn' in locals():
        cur.close()
        conn.close()

# ================== STEP 5: Bonus Programs ==================

# Recursive search
def recursive_search(lst, target, index=0):
    if index >= len(lst):
        return False
    if lst[index] == target:
        return True
    return recursive_search(lst, target, index + 1)

print("\n=== Bonus ===")
numbers = [2, 4, 6, 8, 10, 12]
num=input("Enter Number To Search For : ")
print(f"Search for {num} in list:", recursive_search(numbers,float(num)))


# Generate random 4-digit binary and convert to base 10
binary_str = "".join(str(random.randint(0, 1)) for _ in range(4))
decimal_value = int(binary_str, 2)
print("Random binary:", binary_str, "→ Decimal:", decimal_value)

# Sum of first 50 Fibonacci numbers
fib = [0, 1]
for _ in range(2, 50):
    fib.append(fib[-1] + fib[-2])
print("Sum of first 50 Fibonacci numbers:", sum(fib))
