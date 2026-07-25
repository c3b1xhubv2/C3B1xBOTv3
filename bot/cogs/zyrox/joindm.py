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
from utils.emoji import MESSAGE
from discord.ext import commands

class _joindm(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    """__Join Dm__"""
    def help_custom(self):
              emoji = MESSAGE
              label = "Joindm"
              description = "Show you Commands of Joindm"
              return emoji, label, description
    @commands.group()
    async def __Joindm__(self, ctx: commands.Context):
        """`joindm enable` , `joindm disable` , `joindm message` , `joindm test`"""