from pygments.lexer import RegexLexer
from pygments.token import Keyword, String, Number
from pygments.lexers import _mapping

class CesLexer(RegexLexer):
    name = "CES"
    aliases = ["ces"]
    filenames = ["*.ces"]

    tokens = {
        'root': [
            (r'\b(Int|Float|Str|Bool|Hex|List|Dict|Inst)\b', Keyword.Type),
            (r'\b(class|func|for|if|else|import|include)\b', Keyword),
            (r'"[^"]*"', String),
            (r'#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})', Number.Hex),
            (r'\d+\.\d+', Number.Float),
            (r'\d+', Number.Integer),
        ]
    }

def on_startup(**kwargs):
    _mapping.LEXERS["CesLexer"] = (
        __name__,
        "CES",
        ("ces",),
        ("*.ces",),
        ("text/x-ces",)
    )