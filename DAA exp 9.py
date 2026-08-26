import matplotlib.pyplot as plt


# ---------------- FIRST FIT ----------------

def first_fit(items, capacity=1.0):
    bins = []
    bin_contents = []

    for item in items:
        placed = False

        for i in range(len(bins)):
            if bins[i] >= item:
                bins[i] -= item
                bin_contents[i].append(item)
                placed = True
                break

        if not placed:
            bins.append(capacity - item)
            bin_contents.append([item])

    return bin_contents


# ---------------- FIRST FIT DECREASING ----------------

def first_fit_decreasing(items, capacity=1.0):
    sorted_items = sorted(items, reverse=True)
    return first_fit(sorted_items, capacity)


# ---------------- BEST FIT DECREASING ----------------

def best_fit_decreasing(items, capacity=1.0):
    sorted_items = sorted(items, reverse=True)

    bins = []
    bin_contents = []

    for item in sorted_items:
        best_index = -1
        best_remaining = float('inf')

        for i in range(len(bins)):
            if bins[i] >= item:
                remaining = bins[i] - item

                if remaining < best_remaining:
                    best_remaining = remaining
                    best_index = i

        if best_index != -1:
            bins[best_index] -= item
            bin_contents[best_index].append(item)
        else:
            bins.append(capacity - item)
            bin_contents.append([item])

    return bin_contents


# ---------------- DISPLAY BINS ----------------

def display_bins(name, bins):
    print("\n" + name)
    print("-" * 60)

    for i, items in enumerate(bins, 1):
        used = sum(items)

        bar = "#" * int(used * 20)

        print(
            f"Bin {i}: {items} "
            f"| Used = {used:.1f} "
            f"| [{bar:<20}]"
        )

    print("Total bins:", len(bins))


# ---------------- INPUT ----------------

items = [
    0.5, 0.7, 0.3, 0.9, 0.2,
    0.6, 0.8, 0.4, 0.1, 0.5
]

capacity = 1.0


# ---------------- LOWER BOUND ----------------

total = sum(items)

lower_bound = int(total / capacity)

if total > lower_bound * capacity:
    lower_bound += 1


print("==============================================")
print("          BIN PACKING PROBLEM")
print("==============================================")

print("Items          :", items)
print("Bin Capacity   :", capacity)
print("Total Size     :", total)
print("Lower Bound    :", lower_bound)


# ---------------- APPLY ALGORITHMS ----------------

ff_bins = first_fit(items, capacity)

ffd_bins = first_fit_decreasing(items, capacity)

bfd_bins = best_fit_decreasing(items, capacity)


# ---------------- DISPLAY RESULTS ----------------

display_bins("FIRST FIT (FF)", ff_bins)

display_bins("FIRST FIT DECREASING (FFD)", ffd_bins)

display_bins("BEST FIT DECREASING (BFD)", bfd_bins)


# ---------------- SUMMARY ----------------

print("\n==============================================")
print("                 SUMMARY")
print("==============================================")

print("Lower Bound :", lower_bound)
print("First Fit   :", len(ff_bins), "bins")
print("FFD         :", len(ffd_bins), "bins")
print("BFD         :", len(bfd_bins), "bins")


# =================================================
#                    GRAPH
# =================================================

algorithms = ["First Fit", "FFD", "BFD"]

number_of_bins = [
    len(ff_bins),
    len(ffd_bins),
    len(bfd_bins)
]


plt.figure(figsize=(9, 6))

bars = plt.bar(
    algorithms,
    number_of_bins
)

# Add values on top of bars
for bar in bars:
    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 0.05,
        str(int(height)),
        ha='center',
        fontsize=12
    )


plt.title("Bin Packing Algorithm Comparison")
plt.xlabel("Algorithm")
plt.ylabel("Number of Bins")

plt.ylim(0, max(number_of_bins) + 2)

plt.grid(axis='y', alpha=0.3)

plt.show()