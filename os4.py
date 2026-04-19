# -----------------------------------------
# Disk Scheduling Algorithms Implementation
# -----------------------------------------

# FCFS Algorithm
def fcfs(requests, head):
    seek_time = 0
    sequence = []

    for req in requests:
        seek_time += abs(head - req)
        head = req
        sequence.append(req)

    return seek_time, sequence


# SSTF Algorithm
def sstf(requests, head):
    seek_time = 0
    sequence = []
    reqs = requests.copy()

    while reqs:
        nearest = min(reqs, key=lambda x: abs(x - head))
        seek_time += abs(head - nearest)
        head = nearest
        sequence.append(nearest)
        reqs.remove(nearest)

    return seek_time, sequence


# SCAN Algorithm
def scan(requests, head, disk_size):
    seek_time = 0
    sequence = []

    left = [r for r in requests if r < head]
    right = [r for r in requests if r >= head]

    left.sort(reverse=True)
    right.sort()

    # Move right
    for r in right:
        seek_time += abs(head - r)
        head = r
        sequence.append(r)

    # Go to end
    seek_time += abs(head - (disk_size - 1))
    head = disk_size - 1

    # Move left
    for r in left:
        seek_time += abs(head - r)
        head = r
        sequence.append(r)

    return seek_time, sequence


# C-SCAN Algorithm
def cscan(requests, head, disk_size):
    seek_time = 0
    sequence = []

    left = [r for r in requests if r < head]
    right = [r for r in requests if r >= head]

    left.sort()
    right.sort()

    # Move right
    for r in right:
        seek_time += abs(head - r)
        head = r
        sequence.append(r)

    # Go to end
    seek_time += abs(head - (disk_size - 1))

    # Jump to start
    seek_time += disk_size - 1
    head = 0

    # Move left side
    for r in left:
        seek_time += abs(head - r)
        head = r
        sequence.append(r)

    return seek_time, sequence


# ---------------- MAIN PROGRAM ----------------

# Input
n = int(input("Enter number of requests: "))
requests = list(map(int, input("Enter request sequence: ").split()))
head = int(input("Enter initial head position: "))
disk_size = int(input("Enter disk size: "))

print("\nRequests:", requests)
print("Initial Head:", head)

# Run Algorithms
fcfs_time, fcfs_seq = fcfs(requests, head)
sstf_time, sstf_seq = sstf(requests, head)
scan_time, scan_seq = scan(requests, head, disk_size)
cscan_time, cscan_seq = cscan(requests, head, disk_size)

# Output
print("\n--- Results ---")

print("\nFCFS Seek Time:", fcfs_time)
print("Sequence:", fcfs_seq)

print("\nSSTF Seek Time:", sstf_time)
print("Sequence:", sstf_seq)

print("\nSCAN Seek Time:", scan_time)
print("Sequence:", scan_seq)

print("\nC-SCAN Seek Time:", cscan_time)
print("Sequence:", cscan_seq)

# Comparison
results = {
    "FCFS": fcfs_time,
    "SSTF": sstf_time,
    "SCAN": scan_time,
    "C-SCAN": cscan_time
}

best = min(results, key=results.get)
worst = max(results, key=results.get)

print("\n--- Performance ---")
print("Best Algorithm:", best)
print("Worst Algorithm:", worst)
