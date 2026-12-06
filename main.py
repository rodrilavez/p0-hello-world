def build_greeting(name: str) -> str:
    return f"Hello, {name}!"

def main() -> None:
    message = build_greeting("Rodrigo")
    print(message)

if __name__ == "__main__":
    main()
    