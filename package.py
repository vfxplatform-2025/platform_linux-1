# -*- coding: utf-8 -*-

name = 'platform_linux'

version = '1.0'

default_version = True

description = "Platform configuration for VFX Pipeline"

build_command = "python {root}/rezbuild.py {install}"

def commands():
    env.PLATFORM = "linux"
    env.PLATFORM_NAME.set("linux")
    env.LINUX_DISTRO = "rocky9"

#    with open("/etc/redhat-release") as f:
#        content = f.read()
#        if "Rocky Linux release 9" not in content:  # 9.x 전체 매칭
#            stop(f"Requires Rocky Linux 9.x (Current: {content.strip()}")
    
    # --- 시스템 라이브러리 경로 ---
    env.LD_LIBRARY_PATH.append("/usr/lib64")  # Rocky9 표준 경로
    env.PKG_CONFIG_PATH.append("/usr/lib64/pkgconfig")

    # --- 빌드 환경 지원 ---
    if building:
        env.CMAKE_SYSTEM_NAME = "Linux"

