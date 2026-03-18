#!/usr/bin/env python3
"""项目初始化脚本 - 首次运行前执行以验证环境和依赖"""

import sys
import subprocess

def check_python_version():
    """检查 Python 版本"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("ERROR: Python 3.8+ required")
        sys.exit(1)
    print(f"✓ Python {version.major}.{version.minor}.{version.micro}")

def check_packages():
    """检查依赖包"""
    required_packages = [
        'jqdatasdk',
        'requests',
        'pandas',
        'matplotlib',
        'sklearn',
        'numpy'
    ]
    
    missing = []
    for package in required_packages:
        try:
            __import__(package)
            print(f"✓ {package}")
        except ImportError:
            print(f"✗ {package} - MISSING")
            missing.append(package)
    
    if missing:
        print(f"\nMissing packages: {', '.join(missing)}")
        print("Run: pip install -r requirements.txt")
        return False
    return True

def check_config():
    """检查配置文件"""
    try:
        from src.config import ACCOUNT, PASSWORD
        if ACCOUNT == "YOUR_PHONE_NUMBER" or PASSWORD == "YOUR_PASSWORD":
            print("\n⚠ WARNING: Please configure src/config.py with your credentials")
            return False
        print("✓ config.py configured")
        return True
    except Exception as e:
        print(f"✗ config.py error: {e}")
        return False

def main():
    print("=" * 60)
    print("Commodity Futures Analyzer - Initialization")
    print("=" * 60)
    
    print("\n[1] Python Version Check")
    check_python_version()
    
    print("\n[2] Dependencies Check")
    if not check_packages():
        sys.exit(1)
    
    print("\n[3] Configuration Check")
    check_config()
    
    print("\n" + "=" * 60)
    print("Setup complete! Run: python src/main.py")
    print("=" * 60)

if __name__ == "__main__":
    main()
