import math
seen = set()
dupes = {}


with open("pt1_list.txt", "r") as f:
    for line in f:
        num = line.strip()
        #print(num)

        if num in seen:
            dupes[num] = dupes.get(num, 0) + 1
        else:
            seen.add(num)

#print("Duplicate numbers and their counts:")
#for num, count in dupes.items():
#    print(f"{num}: {count}")

sorted_dupes = sorted(dupes.items(), key=lambda x: x[1], reverse=True)[:3]
for num, count in sorted_dupes:
    print(f"{num}: {count}")

result = math.prod(dupes)