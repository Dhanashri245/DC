# Resources dictionary: R1 and R2 are free initially (None means free)
R = {"R1": None, "R2": None}

# Processes dictionary: each process has resources it holds and may wait for one
P = {
    "P1": {"hold": [], "wait": None},
    "P2": {"hold": [], "wait": None}
}

def request(p, r):
    # If the resource is free, allocate it to the process
    if R[r] is None:
        R[r] = p                     # Mark resource as held by process p
        P[p]["hold"].append(r)       # Add resource to process's hold list
        print(f"{p} got {r}")
    else:
        # Resource is busy → process must wait
        P[p]["wait"] = r             # Record which resource p is waiting for
        print(f"{p} waiting for {r} held by {R[r]}")

# Deadlock simulation
request("P1", "R1")   # P1 gets R1
request("P2", "R2")   # P2 gets R2
request("P1", "R2")   # P1 waits for R2 (held by P2)
request("P2", "R1")   # P2 waits for R1 (held by P1)

# Deadlock detection: both processes are waiting → circular wait
if P["P1"]["wait"] and P["P2"]["wait"]:
    print("\nDEADLOCK DETECTED!")
    print(f"P1 is waiting for {P['P1']['wait']} held by {R[P['P1']['wait']]}")
    print(f"P2 is waiting for {P['P2']['wait']} held by {R[P['P2']['wait']]}")
