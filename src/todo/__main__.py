import sys
import todo.job.close_tasks
from todo.validation.alchemy import setup_validation_alchemy

def main():
    if len(sys.argv) < 2:
        print("Usage: python -m todo [-c | -s]")
        sys.exit(1)

    setup_validation_alchemy()

    match sys.argv[1]:
        case "-c":
            from todo.cli import start_console
            print("Warning: CLI is deprecated")
            start_console()
        case "-s":
            from todo.webapi.server import start_server
            start_server()
        case _:
            print("Invalid option. Use -c for CLI or -s for server.")
            sys.exit(1)

if __name__ == "__main__":
    main()

