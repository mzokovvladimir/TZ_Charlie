# Charlie AI Lesson Core Logic

This Python project implements the core logic for Charlie AI, a voice AI teacher for kids learning English. It handles the lesson flow: greeting → exercises with words → farewell.

## Features

- Manages lesson states (greeting, exercise, farewell)
- Uses Groq LLM to generate character responses
- Handles real-world inputs: silence, off-topic, partial answers
- Teaches 3-5 words per lesson

## Setup

1. Clone or download the repository.

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Get a Groq API key from [Groq Console](https://console.groq.com/).

4. Set the environment variable:

   ```bash
   export GROQ_API_KEY=your_api_key_here
   ```

   On Windows:

   ```cmd
   set GROQ_API_KEY=your_api_key_here
   ```

   Or create a `.env` file in the project root with:

   ```
   GROQ_API_KEY=your_api_key_here
   ```

   The code will automatically load it.

## Running

Run the interactive lesson:

```bash
python main.py
```

Type what the child says, and see Charlie's response. Type 'quit' to exit.

## How it works

- **Flow Management**: The `CharlieLesson` class manages states and current word index.

- **LLM Integration**: Uses Groq's llama-3.1-8b-instant model with carefully crafted prompts to control Charlie's behavior.

- **Prompt Engineering**: Prompts define Charlie's personality and guide responses for different scenarios.

- **Input Handling**: LLM interprets child input and responds appropriately, including redirects for off-topic or silent inputs.

## Example Interaction

```
Start lesson. Type what child says, or 'quit' to exit.
Child: hello
Charlie: Hi! I'm Charlie, your fun fox friend from London! Ready to learn some words?
Child: cat
Charlie: Great! You said cat! Next word.
Child: dog
Charlie: Awesome! Dog is right! Next word.
Child: bird
Charlie: Perfect! Bird! Well done!
Charlie: Bye! See you next time!
```

## Notes

- This is the core text-based logic; voice and animation are not included.
- For production, add error handling, logging, etc.