import time  # For tracking time
import sys   # For system-level operations
import os    # For OS-specific functions

# For Windows
if os.name == 'nt':
    import msvcrt  # For keyboard input on Windows


def kbhit():
    """Check if a key has been pressed (cross-platform)"""
    if os.name == 'nt':
        return msvcrt.kbhit()  # Windows: return True if key pressed
    

def getch():
    """Get a single character without echo (cross-platform)"""
    if os.name == 'nt':
        return msvcrt.getch().decode('utf-8')  # Windows: read one char
    
def main():
    cs = 0       # Flag for critical section (0 = free, 1 = occupied)
    pro = 0      # Process counter
    run = 5.0    # Max time a process can stay in critical section (seconds)
    key = 'a'    # Initial key value

    # Clear screen (cross-platform)
    os.system('cls' if os.name == 'nt' else 'clear')
    print("Press a key (except q) to enter a process: ")
    print("Press q at any time to exit")

    t1 = time.time() - 5  # Initialize last entry time

    while key != 'q':  # Loop until user presses 'q'
        if kbhit():  # Check if a key is pressed
            key = getch()  # Read the key
            if key != 'q':
                if cs != 0:  # If critical section is occupied
                    t2 = time.time()  # Current time
                    if (t2 - t1) > run:  # If process exceeded max time
                        print(f"Process {pro - 1} exited critical section.")
                        cs = 0  # Free critical section
                
                if cs == 0:  # If critical section is free
                    print(f"Process {pro} entered critical section.")
                    cs = 1  # Mark CS as occupied
                    pro += 1  # Increment process counter
                    t1 = time.time()  # Record entry time
                else:  # CS is still occupied
                    print("Error: Another process is currently executing!")

if __name__ == "__main__":
    main()  # Run the main function
