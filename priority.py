n = int(input("Enter number of processes: "))
processes = []
for i in range(n):
    name = "P" + str(i + 1)
    arrival = int(input(f"Enter arrival time of {name}: "))
    burst = int(input(f"Enter burst time of {name}: "))
    priority = int(input(f"Enter priority of {name} (lower number = higher priority): "))
    processes.append([name, arrival, burst, priority])



processes.sort(key=lambda x: x[1])

execution_log = {}
completed = []
current_time = 0
while len(completed) < n:
    # Get ready processes
    ready = [p for p in processes if p[1] <= current_time and p[0] not in completed]

    if ready:
        # Select process with the highest priority (lowest number)
        current_process = min(ready, key=lambda x: x[3])
        name, arrival, burst, priority = current_process
start = max(current_time, arrival)
end = start + burst

while len(completed) < n:
    ready = [p for p in processes if p[1] <= current_time and p[0] not in completed]
    if ready:
        current_process = min(ready, key=lambda x: x[3])
        name, arrival, burst, priority = current_process
        start = max(current_time, arrival)
        end = start + burst
        execution_log[name] = {'arrival': arrival, 'burst': burst, 'priority': priority, 'start': start, 'exit': end, 'TAT': end - arrival, 'WT': end - arrival - burst}
        current_time = end
        completed.append(name)
    else:
        current_time += 1  # CPU idle

print("\nProcess | Arrival | Burst | Priority | Start | Exit | TAT | WT")
print("--------|--------|-------|----------|-------|------|-----|----")
for name in sorted(execution_log.keys(), key=lambda x: int(x[1:])):
    p = execution_log[name]
    print(
    f"{name} | {p['arrival']} | {p['burst']} | {p['priority']} | {p['start']} | {p['exit']} | {p['TAT']}")

avg_TAT = sum(p['TAT'] for p in execution_log.values()) / n
avg_WT = sum(p['WT'] for p in execution_log.values()) / n

print(f"\nAverage Turn Around Time: {avg_TAT:.2f}")
print(f"Average Waiting Time: {avg_WT:.2f}")
