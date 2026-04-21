import os
from dotenv import load_dotenv

load_dotenv()
from lesson import CharlieLesson


def main() -> None:
    """
    The main entry point for starting a lesson session with Charlie.
    This function initialises the CharlieLesson class, manages the input-output cycle,
    and handles the end of the lesson or a forced exit.
    """
    if not os.getenv('GROQ_API_KEY'):
        print("Please set GROQ_API_KEY environment variable.")
        return

    lesson = CharlieLesson()
    print("Start lesson. Type what child says, or 'quit' to exit.")
    try:
        while True:
            user_input: str = input("Child: ").strip()
            if user_input.lower() in ['quit', 'exit', 'вихід']:
                print("Ending session...")
                break
            response: str = lesson.get_response(user_input)
            print(f"Charlie: {response}")
            if lesson.current_state == 'farewell':
                print("--- Lesson Completed ---")
                break
    except KeyboardInterrupt:
        print("\nSession interrupted by user.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
