import os

line = "Salt 45g thin beef patty, sear 40s/side, melt American cheese, set in soft bun with 3 pickles, diced onion, 2 tsp ketchup, 1 tsp mustard, wrap 30s, juicy melty."
out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
with open(out, "w") as f:
    f.write(line + "\n")
print(line)
print(len(line))
