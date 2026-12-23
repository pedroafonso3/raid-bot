from raidbot.bot import RaidBot
from raidbot.config import Settings


def main():
    settings = Settings.from_env()
    RaidBot(settings).run(settings.token)


if __name__ == "__main__":
    main()
