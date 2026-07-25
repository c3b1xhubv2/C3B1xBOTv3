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
from utils.emoji import ZSAFE
from discord.ext import commands


class _antinuke(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    """Antinuke commands"""
  
    def help_custom(self):
		      emoji = ZSAFE
		      label = "Security Commands"
		      description = "Show you Commands of Antinuke"
		      return emoji, label, description

    @commands.group()
    async def __Antinuke__(self, ctx: commands.Context):
        """`antinuke` , `antinuke enable` , `antinuke disable` , `whitelist` , `whitelist @user` , `unwhitelist` , `whitelisted` , `whitelist reset` , `extraowner` , `extraowner set` , `extraowner view` , `extraowner reset`, `nightmode` , `nightmode enable` , `nightmode disable`\n"""

