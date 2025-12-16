n = int(input("Enter number of processes: "))

d = dict()

for i in range(n):
    key = "P" + str(i + 1)
    at = int(input("Enter Arrival Time OF Process: "+str(i+1)+": "))
    bt = int(input("Enter Burst Time Of Process: "+str(i+1)+": "))
    d[key] = [at, bt]

d = sorted(d.items(), key=lambda item: item[1][0])

ET = []
for i in range(len(d)):
    if i == 0:
        ET.append(d[i][1][0] + d[i][1][1])
    else:
        if d[i][1][0] > ET[i - 1]:
            ET.append(d[i][1][0] + d[i][1][1])
        else:
            ET.append(ET[i - 1] + d[i][1][1])
            
TAT = []
for i in range(len(d)):
    TAT.append(ET[i] - d[i][1][0])
    
WT = []    
for i in range(len(d)):
    WT.append(TAT[i] - d[i][1][1])

avg_wt = sum(WT) / n
avg_tat = sum(TAT) / n

print("\nProcess | Arrival | Burst | Exit | Turn Around | Wait |")

for i in range(len(d)):
    print(" ", d[i][0], " | ", d[i][1][0], " | ", d[i][1][1], " | ", ET[i], " | ", TAT[i], " | ", WT[i])

print("\nAverage Waiting Time:", round(avg_wt, 2))
print("Average Turn Around Time:", round(avg_tat, 2))
