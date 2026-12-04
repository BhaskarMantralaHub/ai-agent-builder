import os

from dotenv import load_dotenv


def main():
    # Load values from a local .env file for development.
    # Existing environment variables (including GitHub Actions secrets) take priority.
    load_dotenv()

    # In a local .env file, add: API_KEY=your_local_key
    # In GitHub Actions, expose a repository secret as an environment variable:
    # env:
    #   API_KEY: ${{ secrets.API_KEY }}
    api_key = os.getenv("API_KEY")
    if not api_key:
        raise RuntimeError("API_KEY is missing from .env or the environment.")

    # Never print secret values; only confirm that one is available.
    print("API_KEY is configured.")


if __name__ == "__main__":
    main()
