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
from utils.emoji import ZBAN
from discord.ext import commands


class _ignore(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    """Ignore commands"""

    def help_custom(self):
              emoji = ZBAN
              label = "Ignore Commands"
              description = "Show you Commands of Ignore"
              return emoji, label, description

    @commands.group()
    async def __Ignore__(self, ctx: commands.Context):
        """`ignore` , `ignore command add` , `ignore command remove` , `ignore command show` , `ignore channel add` , `ignore channel remove` , `ignore channel show` , `ignore user add` , `ignore user remove` , `ignore user show` , `ignore bypass add` , `ignore bypass show` , `ignore bypass remove`"""