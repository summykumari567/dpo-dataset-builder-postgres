from db import get_connection
from builder import build_dpo_dataset

def main():
    conn = get_connection()
    build_dpo_dataset(conn)

if __name__ == "__main__":
    main()