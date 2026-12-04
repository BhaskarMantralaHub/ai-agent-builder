# %%
import os

from dotenv import load_dotenv


# %%
def main():
    # Load values from a local .env file for development.
    # Existing environment variables (including GitHub Actions secrets) take priority.
    load_dotenv()

    # In a local .env file, add: FAKE_KEY=fake-api-key-for-demo-only
    # In GitHub Actions, expose a repository secret as an environment variable:
    # env:
    #   FAKE_KEY: ${{ secrets.FAKE_KEY }}
    fake_key = os.getenv("FAKE_KEY")
    if not fake_key:
        raise RuntimeError("FAKE_KEY is missing from .env or the environment.")

    # This is a fake demo value, so it is safe to print.
    print(f"FAKE_KEY={fake_key}")


# %%
if __name__ == "__main__":
    main()
