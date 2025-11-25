# Define process states: True means the process is active/alive
processes = [True, True, True, True, True]  # 5 processes: P0, P1, P2, P3, P4


def fetch_maximum():
    # Function to find the highest-numbered active process
    max_id = -1   # Start with invalid process ID
    for i in range(len(processes)):   # Check each process
        if processes[i] and i > max_id:  # If process is active AND has highest index so far
            max_id = i
    return max_id   # Return highest active process ID


def election():
    total = len(processes)   # Total number of processes (5)

    # STEP 1: Simulate failure of the highest-priority process
    failed = fetch_maximum()   # Find highest active process
    print(f"Process no {failed} fails")
    processes[failed] = False   # Mark it as failed

    # STEP 2: Select initiator of election
    initiator = 2   # Process 2 starts the election
    print("Election Initiated by", initiator)

    # Variables to pass election message in ring structure
    old = initiator                  # Current sender
    newer = (old + 1) % total        # Next process in ring (right side)

    # STEP 3: Election message circulates around the ring
    while True:
        if processes[newer]:   # If next process is alive
            print(f"Process {old} passes Election({old}) to {newer}")
            old = newer        # Token moves to 'newer'
        # Move to the next process in the ring
        newer = (newer + 1) % total

        if newer == initiator:   # Election message completed full circle
            break

    # STEP 4: Highest active process becomes new coordinator
    coordinator = fetch_maximum()
    print(f"Process {coordinator} becomes coordinator")

    # STEP 5: Coordinator message circulates around the ring
    old = coordinator
    newer = (old + 1) % total

    while True:
        if processes[newer]:   # If next process is active
            print(f"Process {old} passes Coordinator({coordinator}) message to process {newer}")
            old = newer        # Move token to next process

        newer = (newer + 1) % total   # Continue around the ring

        if newer == coordinator:   # Message returns to coordinator ⇒ done
            print("End Of Election")
            break


election()
