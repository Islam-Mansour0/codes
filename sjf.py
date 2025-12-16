print("SHORTEST JOB FIRST (SJF) - NON-PREEMPTIVE SCHEDULING")

n = int(input("Enter number of processes: "))
processes = []

for i in range(n):
    name = "P" + str(i + 1)
    arrival = int(input(f"Enter arrival time of {name}: "))
    burst = int(input(f"Enter burst time of {name}: "))
    processes.append([name, arrival, burst])

processes.sort(key=lambda x: x[1])
execution_log = {}
completed = []
current_time = 0
while len(completed) < n:
    # Get all arrived and incomplete processes
    ready = [p for p in processes if p[1] <= current_time and p[0] not in completed]

    if ready:
        # Select process with shortest burst time
        current_process = min(ready, key=lambda x: x[2])
        name, arrival, burst = current_process

        start = max(current_time, arrival)
        end = start + burst

        execution_log[name] = {
            'arrival': arrival,
            'burst': burst,
            'start': start,
            'exit': end,
            'TAT': end - arrival,
            'WT': end - arrival - burst
        }

        current_time = end
        completed.append(name)

    else:
        current_time += 1  # CPU idle

print("\nProcess | Arrival | Burst | Start | Exit | TAT | WT")
print("--------|--------|-------|-------|------|-----|----")
for name in sorted(execution_log.keys(), key=lambda x: int(x[1:])):
    p = execution_log[name]
    print(
        f"{name:^7} | {p['arrival']:^7} | {p['burst']:^5} | {p['start']:^5} | "
        f"{p['exit']:^4} | {p['TAT']:^3} | {p['WT']:^2}"
    )

avg_TAT = sum(p['TAT'] for p in execution_log.values()) / n
avg_WT = sum(p['WT'] for p in execution_log.values()) / n

print("\nAverage Turn Around Time:", round(avg_TAT, 2))
print("Average Waiting Time:", round(avg_WT, 2))
