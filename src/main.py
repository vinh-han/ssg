import os
import sys

from markdown_logic.markdown_actions import extract_title
from markdown_logic.markdown_blocks import markdown_to_html_node
from nodes.textnode import TextNode
from utils import copy_dir


def generate_page(
    from_path: str | os.PathLike[str],
    dest_path: str | os.PathLike[str],
    template_path: str | os.PathLike[str],
    basepath: str | os.PathLike[str]
) -> None:
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    try:
        with open(from_path, "r") as f:
            from_content = f.read()

        with open(template_path, "r") as f:
            template_content = f.read()

        master_html = markdown_to_html_node(markdown=from_content).to_html()
        title = extract_title(from_content)

        template_content = template_content.replace("{{ Title }}", title)
        template_content = template_content.replace("{{ Content }}", master_html)
        template_content = template_content.replace('href="/', f'href="{basepath}')
        template_content = template_content.replace('src="/', f'src="{basepath}')

        os.makedirs(os.path.dirname(dest_path), exist_ok=True)

        with open(dest_path, "w") as f:
            f.write(template_content)
    except Exception as e:
        raise RuntimeError(f"Failed to generate page from {from_path}: {e}") from e


def crawl_dir_for_md(
    path: str | os.PathLike[str],
    md_list: list,
) -> None:
    if not os.path.exists(path):
        raise FileNotFoundError(f"Content directory does not exist: {path}")

    for name in os.listdir(path):
        curr_item = os.path.join(path, name)

        if os.path.isfile(curr_item):
            root, ext = os.path.splitext(curr_item)

            if ext == ".md":
                md_list.append(curr_item)
        else:
            crawl_dir_for_md(curr_item, md_list)


def generate_page_recursive(
    dir_path_content: str | os.PathLike[str],
    dest_dir_path: str | os.PathLike[str],
    template_path: str | os.PathLike[str],
    basepath: str | os.PathLike[str]
) -> None:
    try:
        markdown_files = []
        crawl_dir_for_md(path=dir_path_content, md_list=markdown_files)

        for file in markdown_files:
            rel_path = os.path.relpath(file, dir_path_content)
            dest_path = os.path.join(dest_dir_path, rel_path)
            dest_path = os.path.splitext(dest_path)[0] + ".html"

            generate_page(
                from_path=file,
                dest_path=dest_path,
                template_path=template_path,
                basepath=basepath
            )
    except Exception as e:
        raise RuntimeError(f"Failed to generate pages from {dir_path_content}: {e}") from e


def main():
    try:
        basepath = sys.argv[1]
    except IndexError:
        basepath = "/"

    copy_dir("static", "docs")
    generate_page_recursive(
        dir_path_content="content",
        dest_dir_path="docs",
        template_path="template.html",
        basepath=basepath
    )


if __name__ == "__main__":
    main()
