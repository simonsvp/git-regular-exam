import json


def load_config():
    with open("config.json", "r") as file:
        return json.load(file)


def main():
    config = load_config()
    print(f"Welcome to {config['app_name']}")


if __name__ == "__main__":
    main()