import discord
from discord import app_commands

from raidbot.commands.panel import panel_command
from raidbot.config import Settings
from raidbot.services.raid import RaidService
from raidbot.ui.views import RaidPanel


class RaidBot(discord.Client):
    def __init__(self, settings: Settings):
        super().__init__(intents=discord.Intents.default())
        self.settings = settings
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        guild = discord.Object(id=self.settings.guild_id)
        service = RaidService(self.settings.role_id, self.settings.raid_channel_id)
        view = RaidPanel(service)

        self.add_view(view)
        self.tree.add_command(panel_command(view), guild=guild)
        await self.tree.sync(guild=guild)
