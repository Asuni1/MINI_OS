# process_manager.py

class ProcessManager:
    def __init__(self):
        # Each process: (pid, burst_time)
        self.queue = []

    def add_process(self, pid, burst_time):
        self.queue.append((pid, burst_time))
        print(f"Process {pid} added with burst time {burst_time}.")

    def run_fcfs(self):
        if not self.queue:
            print("No processes in the queue.")
            return

        print("Running FCFS Scheduling with TAT and WT:")
        print(f"{'PID':<5}{'BT':<5}{'TAT':<5}{'WT':<5}")

        current_time = 0
        total_wt = 0
        total_tat = 0

        for pid, bt in self.queue:
            wt = current_time
            tat = wt + bt
            current_time += bt

            total_wt += wt
            total_tat += tat
            
            print(f"{pid:<5}{bt:<5}{tat:<5}{wt:<5}")

        n = len(self.queue)
        print(f"\nAverage Turnaround Time: {total_tat / n:.2f}")
        print(f"Average Waiting Time: {total_wt / n:.2f}")

        self.queue.clear() 

    def list_processes(self):
        """Lists all processes currently in the queue."""
        if not self.queue:
            print("No processes in the queue.")
            return

        print("Current Process Queue:")
        print(f"{'PID':<5}{'BT':<5}")
        for pid, bt in self.queue:
            print(f"{pid:<5}{bt:<5}")

    def reset_processes(self):
        """Clears all processes from the queue."""
        self.queue.clear()
        print("All processes cleared from the queue.")