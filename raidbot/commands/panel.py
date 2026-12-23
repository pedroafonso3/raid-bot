import discord
from discord import app_commands

from raidbot.ui.embeds import panel_embed
from raidbot.ui.views import RaidPanel


def panel_command(view: RaidPanel) -> app_commands.Command:
    @app_commands.command(name="painel", description="Publica o painel de emergência")
    @app_commands.default_permissions(administrator=True)
    async def panel(interaction: discord.Interaction):
        service = view.service
        await interaction.channel.send(
            embed=panel_embed(service.role_id, service.raid_channel_id), view=view
        )
        await interaction.response.send_message("Painel publicado.", ephemeral=True)

    return panel
