import discord

from raidbot.services.raid import RaidService


class RaidPanel(discord.ui.View):
    def __init__(self, service: RaidService):
        super().__init__(timeout=None)
        self.service = service

    @discord.ui.button(
        label="RAID", emoji="⚔️", style=discord.ButtonStyle.danger, custom_id="painel:raid"
    )
    async def raid(self, interaction: discord.Interaction, button: discord.ui.Button):
        if interaction.user.get_role(self.service.role_id) is None:
            await interaction.response.send_message(
                "Você não tem permissão para acionar o painel.", ephemeral=True
            )
            return

        await interaction.response.defer(ephemeral=True, thinking=True)
        result = await self.service.call(interaction.user, interaction.channel)

        if result is None:
            message = "Sala de RAID não encontrada."
        else:
            message = f"{result.moved} movido(s), {result.failed} sem acesso ou com erro."
        await interaction.followup.send(message, ephemeral=True)
