
from backend.app.llm.groq_client import test_groq_connection


if __name__ == "__main__":

    try:
        response = test_groq_connection()

        print("\nGroq connection successful!")
        print("Model response:")
        print(response)

    except Exception as error:

        print("\nGroq connection failed.")
        print("Error:", str(error))
