import os
import shutil
import sys

from generate_page import generate_pages_recursive


def copy_files_recursive(source, destination):
    os.makedirs(destination, exist_ok=True)

    for item in os.listdir(source):
        source_path = os.path.join(source, item)
        destination_path = os.path.join(destination, item)

        if os.path.isfile(source_path):
            print(f"Copying: {source_path} -> {destination_path}")
            shutil.copy(source_path, destination_path)
        else:
            copy_files_recursive(source_path, destination_path)


def copy_directory(source, destination):
    if os.path.exists(destination):
        shutil.rmtree(destination)

    os.makedirs(destination)

    copy_files_recursive(source, destination)


def main():
    basepath = "/"

    if len(sys.argv) > 1:
        basepath = sys.argv[1]

    print(f"Base path: {basepath}")

    copy_directory("static", "docs")

    generate_pages_recursive(
        "content",
        "template.html",
        "docs",
        basepath,
    )


if __name__ == "__main__":
    main()