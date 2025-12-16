print("ROUND ROBIN SCHEDULING")

n = int(input("Enter number of processes: "))
quantum = int(input("Enter time quantum: "))
processes = []
for i in range(n):
    pid = "P" + str(i + 1)
    arrival = int(input(f"Enter arrival time of {pid}: "))
    burst = int(input(f"Enter burst time of {pid}: "))
    processes.append([pid, arrival, burst, burst])

processes.sort(key=lambda x: x[1])
time = 0
queue = []
completed = 0

exit_times = {}
start_times = {}
waiting_time = {}
turnaround_time = {}
execution_order = []

# Track if process has been added to queue
visited = [False] * n

# Add first process when time reaches its arrival
time = processes[0][1]
queue.append(0)
visited[0] = True
while completed < n:
    if not queue:
        for i in range(n):  # next arriving process
            if not visited[i]:
                time = max(time, processes[i][1])  # jump to its arrival time
                queue.append(i)
                visited[i] = True
                break
        continue
# Get next process from queue
idx = queue.pop(0)
pid, arrival, burst, remaining = processes[idx]

# Record first start time
if pid not in start_times:
    start_times[pid] = time
# Execute process for quantum OR remaining time
exec_time = min(quantum, remaining)
processes[idx][3] -= exec_time

# Advance current time
time += exec_time

# Save execution order
execution_order += [pid] * exec_time

# Add new arriving processes during this execution
for i in range(n):
    if not visited[i] and processes[i][1] <= time:
        queue.append(i)
        visited[i]
# Requeue or complete process
if processes[idx][3] > 0:
    queue.append(idx)
else:
    exit_times[pid] = time
    completed += 1

# Compute TAT & WT
for i in range(n):
    pid, arrival, burst, _ = processes[i]
    tat = exit_times[pid] - arrival
    wt = tat - burst
    turnaround_time[pid] = tat
    waiting_time[pid] = wt
# Output
print("\nProcess | Arrival | Burst | Exit | Turn Around | Waiting")
print("--------|--------|-------|------|-------------|--------")
for i in range(n):
    pid = processes[i][0]
    # Output
print("\nProcess | Arrival | Burst | Exit | Turn Around | Waiting")
print("--------|---------|-------|------|-------------|--------")
for i in range(n):
    pid = processes[i][0]
    print(f"{pid} | {processes[i][1]} | {processes[i][2]} | {exit_times[pid]} | {turnaround_time[pid]} | {waiting_time[pid]}")


# Averages
avg_TAT = sum(turnaround_time.values()) / n
avg_WT = sum(waiting_time.values()) / n

print(f"\nAverage Turn Around Time: {avg_TAT:.2f}")
print(f"Average Waiting Time: {avg_WT:.2f}")
