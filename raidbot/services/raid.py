import asyncio
from dataclasses import dataclass

import discord

ALERT_COOLDOWN = 60
ALERT_LIFETIME = 300


@dataclass
class RaidResult:
    moved: int = 0
    failed: int = 0


class RaidService:
    def __init__(self, role_id: int, raid_channel_id: int):
        self.role_id = role_id
        self.raid_channel_id = raid_channel_id
        self._lock = asyncio.Lock()
        self._last_alert: float | None = None

    async def call(
        self, member: discord.Member, text_channel: discord.abc.Messageable
    ) -> RaidResult | None:
        target = member.guild.get_channel(self.raid_channel_id)
        if target is None:
            return None

        async with self._lock:
            result = await self._move_members(target, member)
            await self._alert(target, member, text_channel)
        return result

    async def _move_members(
        self, target: discord.VoiceChannel, author: discord.Member
    ) -> RaidResult:
        channels = target.category.voice_channels if target.category else target.guild.voice_channels
        result = RaidResult()

        for channel in channels:
            if channel.id == target.id:
                continue
            for member in list(channel.members):
                if not target.permissions_for(member).connect:
                    result.failed += 1
                    continue
                try:
                    await member.move_to(target, reason=f"RAID acionado por {author}")
                    result.moved += 1
                except discord.HTTPException:
                    result.failed += 1
        return result

    async def _alert(
        self,
        target: discord.VoiceChannel,
        author: discord.Member,
        text_channel: discord.abc.Messageable,
    ) -> None:
        now = asyncio.get_running_loop().time()
        if self._last_alert is not None and now - self._last_alert < ALERT_COOLDOWN:
            return

        self._last_alert = now
        await text_channel.send(
            f"🚨 <@&{self.role_id}> **RAID!** Acionado por {author.mention}. Entrem em {target.mention}",
            allowed_mentions=discord.AllowedMentions(roles=True, users=False),
            delete_after=ALERT_LIFETIME,
        )
