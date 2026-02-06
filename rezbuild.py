# -*- coding: utf-8 -*-
import os
import sys
import shutil

def clean_install_dir(path):
    if os.path.exists(path):
        print(f"🧹 Cleaning existing install path: {path}")
        shutil.rmtree(path)
    os.makedirs(path, exist_ok=True)

def copy_package_py(source_path, install_path):
    pkg_py = os.path.join(source_path, "package.py")
    dst = os.path.join(install_path, "package.py")
    print(f"📄 Copying package.py → {dst}")
    shutil.copy(pkg_py, dst)

def build(source_path, build_path, install_path, targets):
    version = os.environ.get("REZ_BUILD_PROJECT_VERSION", "1.0")

    # 고정 install 경로
    if "install" in targets:
        install_path = f"/core/Linux/APPZ/packages/platform_linux/{version}"
        clean_install_dir(install_path)

    copy_package_py(source_path, install_path)

    print("✅ platform-linux build complete.")

if __name__ == "__main__":
    build(
        source_path=os.environ["REZ_BUILD_SOURCE_PATH"],
        build_path=os.environ["REZ_BUILD_PATH"],
        install_path=os.environ["REZ_BUILD_INSTALL_PATH"],
        targets=sys.argv[1:]
    )

