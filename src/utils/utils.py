import os
import shutil


def copy_dir(
    src: str | os.PathLike[str],
    dest: str | os.PathLike[str]
) -> None:
    src = os.path.abspath(src)
    dest = os.path.abspath(dest)

    # if not os.path.exists(src):
    #     os.mkdir(src)

    if not os.path.exists(src):
        raise FileNotFoundError(f"Source directory does not exist: {src}")

    if os.path.exists(dest):
        shutil.rmtree(dest)

    os.mkdir(dest)

    for name in os.listdir(src):
        src_path = os.path.join(src, name)
        dest_path = os.path.join(dest, name)

        if os.path.isfile(src_path):
            print(f"Copying file: {src_path} -> {dest_path}")
            shutil.copy(src_path, dest_path)
        else:
            print(f"Entering directory: {src_path}")
            copy_dir(src_path, dest_path)


