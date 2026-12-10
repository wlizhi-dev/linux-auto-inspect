import platform
import os

def get_system_info():
    print("=== 系统信息 ===")
    print(f"操作系统: {platform.system()} {platform.release()}")
    print(f"当前用户: {os.getlogin()}")

if __name__ == "__main__":
    get_system_info()