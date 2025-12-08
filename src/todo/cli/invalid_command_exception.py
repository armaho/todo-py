class InvalidCommandException(Exception):
    def __init__(self, command: str) -> None:
        super().__init__(f"invalid command {command}")
