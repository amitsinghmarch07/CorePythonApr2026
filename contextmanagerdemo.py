class ProgramOutput:
    def __init__(self) -> None:
        ...

    def __enter__(self):
        print("entered")
    
    def __exit__(self, exc_type, exc, tb):
        print("exit")

with ProgramOutput():
    print("Hello")