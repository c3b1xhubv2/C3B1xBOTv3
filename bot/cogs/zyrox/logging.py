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
from utils.emoji import CAST
from discord .ext import commands 

class _logging (commands .Cog ):
    def __init__ (self ,bot ):
        self .bot =bot 

    """Logging commands"""

    def help_custom (self ):
		      emoji =CAST
		      label ="Logging Commands"
		      description ="Shows you the commands of logging"
		      return emoji ,label ,description 

    @commands .group ()
    async def __Logging__ (self ,ctx :commands .Context ):
        """`log`, `log enable`, `log disable`, `log config`, `log ignore`, `log status`, `log toggle`"""
