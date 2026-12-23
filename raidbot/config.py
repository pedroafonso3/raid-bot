import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    token: str
    guild_id: int
    role_id: int
    raid_channel_id: int

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(
            token=os.environ["DISCORD_TOKEN"],
            guild_id=int(os.environ["GUILD_ID"]),
            role_id=int(os.environ["CARGO_ID"]),
            raid_channel_id=int(os.environ["CANAL_RAID_ID"]),
        )
