"""Main entry point for the Mood Meter console application."""

from mood_manager import log_mood, fetch_all_moods, generate_analytics
from utils import VALID_MOODS, validate_mood, validate_intensity


def display_menu():
    """Print the main application menu."""
    print("\n=== MOOD METER TRACKER ===")
    print("1. Log Current Mood")
    print("2. View Mood History")
    print("3. View Mood Analytics")
    print("4. Exit")


def handle_log_mood():
    """Prompt user for mood details and save the entry."""
    print(f"\nAvailable Moods: {', '.join(VALID_MOODS)}")
    try:
        raw_mood = input("Enter your mood: ")
        mood = validate_mood(raw_mood)

        raw_intensity = input("Enter intensity (1-10): ")
        intensity = validate_intensity(raw_intensity)

        note = input("Add a short note (optional): ").strip() or "No note"
        log_mood(mood, intensity, note)
        print("Mood logged successfully!")
    except ValueError as err:
        print(f"Input Error: {err}")


def handle_view_history():
    """Display all recorded mood entries."""
    records = fetch_all_moods()
    if not records:
        print("\nNo mood entries found yet.")
        return

    print("\n--- MOOD HISTORY ---")
    for idx, row in enumerate(records, start=1):
        print(
            f"{idx}. [{row['Timestamp']}] {row['Mood']} "
            f"(Intensity: {row['Intensity']}/10) - {row['Note']}"
        )


def handle_analytics():
    """Display summary statistics of logged moods."""
    stats = generate_analytics()
    if not stats:
        print("\nNot enough data to generate analytics.")
        return

    print("\n--- MOOD ANALYTICS ---")
    print(f"Total Logs: {stats['total_entries']}")
    print(f"Average Intensity: {stats['average_intensity']}/10")
    print(f"Unique Moods Experienced: {', '.join(stats['unique_moods'])}")
    print("Breakdown by Mood:")
    for mood, count in stats["mood_counts"].items():
        print(f"  - {mood}: {count} time(s)")


def main():
    """Run the main menu loop."""
    while True:
        display_menu()
        choice = input("Select an option (1-4): ").strip()

        if choice == "1":
            handle_log_mood()
        elif choice == "2":
            handle_view_history()
        elif choice == "3":
            handle_analytics()
        elif choice == "4":
            print("Exiting Mood Meter. Take care!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()