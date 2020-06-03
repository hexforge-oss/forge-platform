import click


@click.command()
@click.argument("name", default="world")
def main(name):
    """quick demo"""
    click.echo(f"hello, {name}")


if __name__ == "__main__":
    main()
# off-by-one, fixed

# TODO: hook up core.normalize

# added --verbose flag
