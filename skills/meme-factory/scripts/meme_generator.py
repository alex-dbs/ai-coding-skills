#!/usr/bin/env python3
"""Meme Generator Helper.

A Python interface for the memegen.link API to generate memes programmatically.

Usage:
    python meme_generator.py generate buzz "memes" "memes everywhere"
    python meme_generator.py padme "Put it in the backlog." "So we can fix it later, right?" "So we can fix it later, right?"
    python meme_generator.py list-templates
    python meme_generator.py suggest "deployment success"

Or import as a module:
    from meme_generator import MemeGenerator
    meme = MemeGenerator()
    url = meme.generate("buzz", "hello", "world")
"""

import argparse
import urllib.parse


class MemeGenerator:
    """Generate memes using the memegen.link API."""

    BASE_URL = "https://api.memegen.link"

    # Popular templates with their use cases
    TEMPLATES = {
        "buzz": "X, X everywhere (Buzz Lightyear)",
        "drake": "Comparing two options (Drake Hotline Bling)",
        "success": "Celebrating wins (Success Kid)",
        "fine": "Things going wrong (This is Fine Dog)",
        "fry": "Uncertainty (Futurama Fry)",
        "changemind": "Controversial opinions (Change My Mind)",
        "distracted": "Priorities/distractions (Distracted Boyfriend)",
        "yodawg": "Yo dawg, I heard you like X (Xzibit)",
        "interesting": "I don't always X (Most Interesting Man)",
        "mordor": "One does not simply X (Boromir)",
        "yuno": "Y U NO (Y U NO Guy)",
        "doge": "Much X, very Y (Doge)",
        "wonka": "Condescending statements (Wonka)",
        "ancient": "Aliens/conspiracy (Ancient Aliens Guy)",
        "skeptical": "Skeptical reactions (Third World Skeptical Kid)",
        "awesome": "Good/bad situations (Awesome/Awkward Penguin)",
        "rollsafe": "Can't X if Y (Roll Safe)",
        "surprised": "Surprised reactions (Surprised Pikachu)",
        "thinking": "Thinking/pondering (Thinking Guy)",
        "boardroom": "Bad suggestions (Boardroom Meeting)",
        "right": "Anakin and Padme, 3 texts after the _/_ prefix (Padme, Star Wars)",
    }

    # Context-based template suggestions
    CONTEXT_MAP = {
        "success": ["success", "awesome"],
        "failure": ["fine", "yuno"],
        "comparison": ["drake", "awesome", "distracted"],
        "uncertainty": ["fry", "suspicious"],
        "statement": ["buzz", "yodawg", "interesting", "mordor", "changemind"],
        "reaction": ["success", "fine", "surprised", "thinking"],
        "humor": ["doge", "wonka", "ancient", "rollsafe"],
        "deployment": ["success", "fine", "interesting"],
        "testing": ["success", "fry", "interesting"],
        "debugging": ["fine", "fry", "buzz"],
        "documentation": ["yodawg", "buzz", "wonka"],
        "padme": ["right"],
    }

    def __init__(self) -> None:
        """Initialize the meme generator."""

    def _format_text(self, text: str) -> str:
        """Format text for URL inclusion following memegen rules."""
        replacements = {
            " ": "_",
            "-": "--",
            "_": "__",
            "?": "~q",
            "%": "~p",
            "#": "~h",
            "/": "~s",
            '"': "''",
        }

        escaped = "".join(replacements.get(char, char) for char in text)

        # Percent-encode any remaining reserved characters while preserving
        # memegen's escape sequences and allowed characters.
        return urllib.parse.quote(escaped, safe="-_~")

    def _build_url(  # noqa: PLR0913
        self,
        template: str,
        texts: list[str],
        extension: str = "png",
        width: int | None = None,
        height: int | None = None,
        layout: str | None = None,
        style: str | None = None,
        font: str | None = None,
    ) -> str:
        """Build a meme URL from a template and its text lines."""
        lines = [self._format_text(text) if text else "_" for text in texts]
        url = f"{self.BASE_URL}/images/{template}/{'/'.join(lines)}.{extension}"

        params = {}
        if width:
            params["width"] = str(width)
        if height:
            params["height"] = str(height)
        if layout:
            params["layout"] = layout
        if style:
            params["style"] = style
        if font:
            params["font"] = font

        if params:
            query_string = urllib.parse.urlencode(params)
            url = f"{url}?{query_string}"

        return url

    def generate(  # noqa: PLR0913
        self,
        template: str,
        top_text: str = "",
        bottom_text: str = "",
        extension: str = "png",
        width: int | None = None,
        height: int | None = None,
        layout: str | None = None,
        style: str | None = None,
        font: str | None = None,
    ) -> str:
        """Generate a meme URL.

        Args:
            template: Template name (e.g., 'buzz', 'drake')
            top_text: Text for the top of the meme
            bottom_text: Text for the bottom of the meme
            extension: Image format ('png', 'jpg', 'webp', 'gif')
            width: Optional width in pixels
            height: Optional height in pixels
            layout: Optional layout ('top', 'bottom', 'default')
            style: Optional style or custom background URL
            font: Optional font name

        Returns:
            URL to the generated meme

        """
        return self._build_url(
            template,
            [top_text, bottom_text],
            extension=extension,
            width=width,
            height=height,
            layout=layout,
            style=style,
            font=font,
        )

    def generate_padme(  # noqa: PLR0913
        self,
        statement: str,
        question: str,
        repeated_question: str,
        extension: str = "png",
        width: int | None = None,
        height: int | None = None,
        layout: str | None = None,
        style: str | None = None,
        font: str | None = None,
    ) -> str:
        """Generate an Anakin and Padme meme with three texts.

        The `right` template has five text slots. The first two stay empty so
        the three texts appear in the classic Padme layout.

        Args:
            statement: Anakin's statement in the first panel
            question: Padme's question in the second panel
            repeated_question: Padme's repeated question in the last panel
            extension: Image format ('png', 'jpg', 'webp', 'gif')
            width: Optional width in pixels
            height: Optional height in pixels
            layout: Optional layout ('top', 'bottom', 'default')
            style: Optional style or custom background URL
            font: Optional font name

        Returns:
            URL to the generated meme

        """
        return self._build_url(
            "right",
            ["", "", statement, question, repeated_question],
            extension=extension,
            width=width,
            height=height,
            layout=layout,
            style=style,
            font=font,
        )

    def suggest_template_for_context(self, context: str) -> str:
        """Suggest a template based on context.

        Args:
            context: Description of the situation (e.g., 'deployment success')

        Returns:
            Suggested template name

        """
        context_lower = context.lower()

        # Check for keyword matches
        for key, templates in self.CONTEXT_MAP.items():
            if key in context_lower:
                return templates[0]

        # Default fallback
        return "buzz"

    def list_templates(self) -> dict[str, str]:
        """List all available templates with descriptions.

        Returns:
            Dictionary of template names and descriptions

        """
        return self.TEMPLATES

    def get_markdown_image(self, url: str, alt_text: str = "Meme", width: int | None = None) -> str:
        """Generate markdown for embedding the meme image.

        Args:
            url: The meme URL
            alt_text: Alternative text for the image
            width: Optional width specification

        Returns:
            Markdown image syntax

        """
        if width:
            return f'<img src="{url}" alt="{alt_text}" width="{width}"/>'
        return f"![{alt_text}]({url})"


def main() -> None:
    """CLI interface for the meme generator."""
    parser = argparse.ArgumentParser(description="Generate memes using memegen.link")
    subparsers = parser.add_subparsers(dest="command", help="Command to run")

    def add_common_options(command_parser: argparse.ArgumentParser) -> None:
        command_parser.add_argument(
            "--extension", "-e", default="png", help="Image format (png, jpg, webp, gif)"
        )
        command_parser.add_argument("--width", "-w", type=int, help="Image width")
        command_parser.add_argument("--height", type=int, help="Image height")
        command_parser.add_argument("--layout", "-l", help="Layout (top, bottom, default)")
        command_parser.add_argument("--markdown", "-m", action="store_true", help="Output as markdown")

    # Generate command
    generate_parser = subparsers.add_parser("generate", help="Generate a meme")
    generate_parser.add_argument("template", help="Template name (e.g., buzz, drake)")
    generate_parser.add_argument("top", help="Top text")
    generate_parser.add_argument("bottom", nargs="?", default="", help="Bottom text")
    add_common_options(generate_parser)

    # Padme command
    padme_parser = subparsers.add_parser("padme", help="Generate a Padme meme with three texts")
    padme_parser.add_argument("statement", help="Anakin's statement")
    padme_parser.add_argument("question", help="Padme's question")
    padme_parser.add_argument("repeated_question", help="Padme's repeated question")
    add_common_options(padme_parser)

    # List templates command
    subparsers.add_parser("list-templates", help="List all available templates")

    # Suggest template command
    suggest_parser = subparsers.add_parser("suggest", help="Suggest template for context")
    suggest_parser.add_argument("context", help="Context description")

    args = parser.parse_args()
    generator = MemeGenerator()

    if args.command == "generate":
        url = generator.generate(
            template=args.template,
            top_text=args.top,
            bottom_text=args.bottom,
            extension=args.extension,
            width=args.width,
            height=args.height,
            layout=args.layout,
        )
        print(generator.get_markdown_image(url) if args.markdown else url)

    elif args.command == "padme":
        url = generator.generate_padme(
            statement=args.statement,
            question=args.question,
            repeated_question=args.repeated_question,
            extension=args.extension,
            width=args.width,
            height=args.height,
            layout=args.layout,
        )
        print(generator.get_markdown_image(url) if args.markdown else url)

    elif args.command == "list-templates":
        for name, description in sorted(generator.list_templates().items()):
            print(f"{name}: {description}")

    elif args.command == "suggest":
        print(generator.suggest_template_for_context(args.context))

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
