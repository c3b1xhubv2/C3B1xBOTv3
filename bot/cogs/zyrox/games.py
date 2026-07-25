# ╔══════════════════════════════════════════════════════════════════╗
# ║                                                                  ║
# ║    ██████╗██████╗ ██████╗  ██╗██╗  ██╗██╗  ██╗██╗   ██╗██████╗  ║
# ║   ██╔════╝╚════██╗██╔══██╗███║╚██╗██╔╝██║  ██║██║   ██║██╔══██╗ ║
# ║   ██║      █████╔╝██████╔╝╚██║ ╚███╔╝ ███████║██║   ██║██████╔╝ ║
# ║   ██║      ╚═══██╗██╔══██╗ ██║ ██╔██╗ ██╔══██║██║   ██║██╔══██╗ ║
# ║   ╚██████╗██████╔╝██████╔╝ ██║██╔╝ ██╗██║  ██║╚██████╔╝██████╔╝ ║
# ║    ╚═════╝╚═════╝ ╚═════╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝ ╚═════╝ ║
# ║                                                                  ║
# ║            © 2026 C3B1XHUB — All Rights Reserved              ║
# ║                                                                  ║
# ║   discord  ──  https://discord.gg/c3b1xhub                      ║
# ║   youtube  ──  https://youtube.com/@C3B1XHUB                   ║
# ║   github   ──  https://github.com/C3B1XHUB                        ║
# ║                                                                  ║
# ╚══════════════════════════════════════════════════════════════════╝

import discord
from utils.emoji import GAMES
from discord.ext import commands


class _games(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    """Games commands"""

    def help_custom(self):
        emoji = GAMES
        label = "Games Commands"
        description = "Show you Commands of Games"
        return emoji, label, description

    @commands.group()
    async def __Games__(self, ctx: commands.Context):
        """`blackjack` , `chess` , `tic-tac-toe` , `country-guesser` , `rps` , `lights-out` , `wordle` , `2048` , `memory-game` , `number-slider` , `battleship` , `connect-four` , `slots`, `counting`"""
