import typer
from eye_code.eye_platform_core import encode_folder_to_eye, decode_eye_to_folder

app = typer.Typer(help="EYE-CODE: modular compressor with AI, ZPAQ, pipelines, and encryption.")

@app.command()
def compress(
    in_folder: str = typer.Argument(..., help="Folder to compress"),
    out_eye: str = typer.Argument(..., help="Output .eye file path"),
    ai: bool = typer.Option(True, "--ai/--no-ai", help="Enable AI features (AI plugins, AI text tokenizer)"),
    password: str = typer.Option(None, "--password", "-p", help="Encrypt output using AES-GCM"),
    plugin: str = typer.Option(
        None,
        "--plugin",
        "-P",
        help="Force plugin: text|text-ai|image|audio|binary|zpaq|pipeline"
    )
):
    """
    Compress an entire folder into a single EYE-CODE manifest.
    """
    result = encode_folder_to_eye(
        in_folder,
        out_eye,
        use_ai=ai,
        password=password,
        plugin_override=plugin
    )
    typer.secho(f"✔ Compressed → {result}", fg=typer.colors.GREEN)


@app.command()
def decompress(
    in_eye: str = typer.Argument(..., help="Input .eye or .eye.enc"),
    out_folder: str = typer.Argument(..., help="Folder to extract into"),
    password: str = typer.Option(None, "--password", "-p", help="Password for AES-GCM decryption"),
):
    """
    Restore files from an EYE-CODE manifest archive.
    """
    result = decode_eye_to_folder(in_eye, out_folder, password=password)
    typer.secho(f"✔ Restored → {result}", fg=typer.colors.GREEN)


if __name__ == "__main__":
    app()
