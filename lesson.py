import os
from typing import List
from groq import Groq


class CharlieLesson:
    """
    The class for running an interactive English lesson featuring Charlie the fox.
    It uses the Groq API to generate the character’s responses, helping
    children learn words through play.
    """

    def __init__(self) -> None:
        """The method that initialises the lesson state, the word list and the API client."""
        self.words: List[str] = ['cat', 'dog', 'bird']
        self.current_state: str = 'greeting'
        self.current_word_index: int = 0
        self.client: Groq = Groq(api_key=os.getenv('GROQ_API_KEY'))

    def get_response(self, user_input: str) -> str:
        """
        The method that processes user input based on the current state of the lesson.

        Args:
            user_input: Text entered by the user (child).

        Returns:
            A text response from the character Charlie.
        """
        if self.current_state == 'greeting':
            response = self._generate_greeting()
            self.current_state = 'exercise'
            return response
        elif self.current_state == 'exercise':
            if self.current_word_index >= len(self.words):
                self.current_state = 'farewell'
                return self._generate_farewell()
            response = self._generate_exercise_response(user_input)
            # Check if response indicates moving to next word
            if 'next' in response.lower() and 'word' in response.lower():
                self.current_word_index += 1
            return response
        elif self.current_state == 'farewell':
            return self._generate_farewell()

    def _generate_greeting(self) -> str:
        """The method that generates the opening greeting from Charlie."""
        prompt = """You are Charlie, an 8-year-old fox from London. You are playful and kind. Speak shortly and simply, 
        encourage kids. Start the lesson with a greeting."""
        return self._call_llm(prompt)

    def _generate_exercise_response(self, user_input: str) -> str:
        """
        The method that generates a response during the exercise based on the current word.

        Args:
            user_input: The child's response.
        """
        word = self.words[self.current_word_index]
        prompt = f"""You are Charlie, an 8-year-old fox from London. You are playful and kind. 
        Speak shortly and simply, encourage kids.
        Current lesson word: {word}
        Child said: "{user_input}"
        Respond to the child. If they said the word or something related, praise and say 'Great! Next word'. 
        If wrong, hint gently. If off-topic, redirect to the word. If silent or empty, ask again.
        Keep response short."""
        return self._call_llm(prompt)

    def _generate_farewell(self) -> str:
        """The method that generates a farewell message at the end of the lesson."""
        prompt = """You are Charlie, an 8-year-old fox from London. You are playful and kind. 
        Speak shortly and simply, encourage kids. End the lesson with a farewell."""
        return self._call_llm(prompt)

    def _call_llm(self, prompt: str) -> str:
        """
        The method that sends a request to the Groq API and returns a cleaned-up response.

        Args:
            prompt: The text of the instruction for the model.

        Returns:
            The text of the response from the LLM.
        """
        response = self.client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content.strip()
