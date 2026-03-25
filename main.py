class Task:
    def __init__(self, name, deadline, duration, priority):
        self.name = name
        self.deadline = deadline
        self.duration = duration
        self.priority = priority

def optimize_schedule(tasks):
    tasks.sort(key=lambda x: (x.deadline, -x.priority))
    
    total_time = 0
    
    print("\nOptimal Order:\n")
    
    for i, task in enumerate(tasks, start=1):
        total_time += task.duration
        print(f"{i}. {task.name} (Deadline: {task.deadline}, Duration: {task.duration} hrs, Priority: {task.priority})")
    
    print("\nTotal time required:", total_time, "hrs")

def main():
    n = int(input("Enter number of tasks: "))
    
    tasks = []
    
    for i in range(n):
        print(f"\nEnter details for task {i+1}")
        
        name = input("Task name: ")
        deadline = int(input("Deadline (day number): "))
        duration = int(input("Time required (hours): "))
        priority = int(input("Priority (1-5): "))
        
        tasks.append(Task(name, deadline, duration, priority))
    
    optimize_schedule(tasks)

main()