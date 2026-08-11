import os

from markdown_to_html import markdown_to_html_node


def extract_title(markdown: str) -> str:
    lines = markdown.split("\n")

    for line in lines:
        if line.startswith("# "):
            return line[2:].strip()

    raise ValueError("No h1 header found")


def generate_page(
    from_path: str,
    template_path: str,
    dest_path: str,
    basepath: str,
) -> None:
    print(
        f"Generating page from {from_path} "
        f"to {dest_path} using {template_path}"
    )

    with open(from_path, "r") as markdown_file:
        markdown = markdown_file.read()

    with open(template_path, "r") as template_file:
        template = template_file.read()

    html_node = markdown_to_html_node(markdown)
    html_content = html_node.to_html()

    title = extract_title(markdown)

    full_html = template.replace("{{ Title }}", title)
    full_html = full_html.replace("{{ Content }}", html_content)

    full_html = full_html.replace('href="/', f'href="{basepath}')
    full_html = full_html.replace('src="/', f'src="{basepath}')

    destination_directory = os.path.dirname(dest_path)

    if destination_directory:
        os.makedirs(destination_directory, exist_ok=True)

    with open(dest_path, "w") as output_file:
        output_file.write(full_html)


def generate_pages_recursive(
    content_dir: str,
    template_path: str,
    destination_dir: str,
    basepath: str,
) -> None:
    for item in os.listdir(content_dir):
        source_path = os.path.join(content_dir, item)
        destination_path = os.path.join(destination_dir, item)

        if os.path.isdir(source_path):
            generate_pages_recursive(
                source_path,
                template_path,
                destination_path,
                basepath,
            )

        elif item.endswith(".md"):
            destination_path = os.path.splitext(destination_path)[0] + ".html"

            generate_page(
                source_path,
                template_path,
                destination_path,
                basepath,
            )