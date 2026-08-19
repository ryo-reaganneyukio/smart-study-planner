import sys

def calculate_priority(days_left, difficulty):
    """
    Weighted Priority Formula:
    - Urgency weight (Days Left): 60%
    - Difficulty weight (Scale 1-5): 40%
    """
    # Shorter deadline = higher urgency score (Max 10)
    urgency_score = max(1, 10 - days_left)
    difficulty_score = difficulty * 2  # Scale 1-5 up to 10
    
    total_score = (urgency_score * 0.6) + (difficulty_score * 0.4)
    return round(total_score, 2)

def main():
    print("=" * 45)
    print("      📚 SMART STUDY PLANNER QUEUE")
    print("=" * 45)

    try:
        num_tasks = int(input("How many tasks do you want to add today? "))
    except ValueError:
        print("Please enter a valid number.")
        return

    tasks = []

    for i in range(1, num_tasks + 1):
        print(f"\n--- Task #{i} ---")
        name = input("Task Name: ")
        
        while True:
            try:
                days_left = int(input("Days left until deadline: "))
                difficulty = int(input("Difficulty level (1-5, where 5 is hardest): "))
                if 1 <= difficulty <= 5 and days_left >= 0:
                    break
                print("⚠️ Please enter valid numbers (Difficulty must be 1-5).")
            except ValueError:
                print("⚠️ Please enter integer numbers.")

        priority_score = calculate_priority(days_left, difficulty)
        
        tasks.append({
            "name": name,
            "days_left": days_left,
            "difficulty": difficulty,
            "priority": priority_score
        })

    # Sort tasks by priority score in descending order (highest score first)
    sorted_tasks = sorted(tasks, key=lambda x: x["priority"], reverse=True)

    print("\n" + "=" * 45)
    print("  🔥 YOUR PRIORITIZED STUDY SCHEDULE")
    print("=" * 45)

    for rank, task in enumerate(sorted_tasks, start=1):
        print(f"\n[{rank}] {task['name'].upper()}")
        print(f"    • Priority Score : {task['priority']} / 10")
        print(f"    • Days Remaining : {task['days_left']} day(s)")
        print(f"    • Difficulty     : {task['difficulty']} / 5")

    print("\nGood luck studying! Focus on Task #1 first. 🚀")

if __name__ == "__main__":
    main()
