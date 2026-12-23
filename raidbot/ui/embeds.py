import discord


def panel_embed(role_id: int, raid_channel_id: int) -> discord.Embed:
    return discord.Embed(
        title="🚨 CENTRAL DE EMERGÊNCIA",
        description=(
            "⚠️ **ALERTA MÁXIMO DE COMBATE!**\n\n"
            f"🔴 **RAID** → <#{raid_channel_id}>\n"
            "Ataque ou defesa: reúne todo o time na mesma sala.\n\n"
            "⚡ **Como funciona**\n"
            "• O botão move quem está nas salas de voz desta categoria, conforme o acesso de cada um.\n"
            f"• Só quem tem o cargo <@&{role_id}> pode acionar."
        ),
        color=discord.Color.red(),
    )
