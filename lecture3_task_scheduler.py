import heapq

class TaskScheduler:
    """OS Task Scheduler implemented with a Max-Heap."""
    def __init__(self):
        # Python's heapq is a min-heap, so we store negative priorities
        self._heap = []
        self._counter = 0  # Tie-breaker for equal priorities (FIFO)

    def insert(self, task_name, priority):
        """Insert a task with a given priority (higher = more urgent)."""
        heapq.heappush(self._heap, (-priority, self._counter, task_name))
        self._counter += 1
        print(f"Inserted: '{task_name}' (priority={priority})")

    def extract_max(self):
        """Remove and return the highest-priority task."""
        if not self._heap:
            return None
        neg_priority, _, task_name = heapq.heappop(self._heap)
        return task_name, -neg_priority

    def is_empty(self):
        return len(self._heap) == 0

if __name__ == "__main__":
    scheduler = TaskScheduler()
    scheduler.insert("Background Sync", 2)
    scheduler.insert("Kernel Interrupt", 10)
    scheduler.insert("User Click Event", 7)
    scheduler.insert("Log Writer", 2)
    scheduler.insert("Security Alert", 9)

    print("\nExecution Order (Highest Priority First):")
    while not scheduler.is_empty():
        name, prio = scheduler.extract_max()
        print(f"  Executing '{name}' (priority={prio})")
