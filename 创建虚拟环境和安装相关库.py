import os
import sys
import subprocess
import platform

def create_virtual_environment():
    """创建虚拟环境并安装依赖包"""
    
    # 虚拟环境名称 - 使用英文避免潜在问题
    venv_name = "research_plan_env"
    
    # 检测操作系统
    is_windows = platform.system() == "Windows"
    is_linux = platform.system() == "Linux"
    is_mac = platform.system() == "Darwin"
    
    print("=" * 60)
    print("正在为'研究计划'项目创建虚拟环境")
    print("=" * 60)
    
    # 1. 创建虚拟环境
    print(f"\n1. 创建虚拟环境: {venv_name}")
    try:
        # 修正：使用正确的模块名 'venv' 而不是 'ven'
        subprocess.run([sys.executable, "-m", "venv", venv_name], check=True)
        print("   ✓ 虚拟环境创建成功")
    except subprocess.CalledProcessError as e:
        print(f"   ✗ 虚拟环境创建失败: {e}")
        print("   正在尝试其他方法...")
        return False
    
    # 确定激活脚本路径和Python路径
    if is_windows:
        activate_script = os.path.join(venv_name, "Scripts", "activate")
        python_executable = os.path.join(venv_name, "Scripts", "python.exe")
        pip_executable = os.path.join(venv_name, "Scripts", "pip.exe")
    else:
        activate_script = os.path.join(venv_name, "bin", "activate")
        python_executable = os.path.join(venv_name, "bin", "python")
        pip_executable = os.path.join(venv_name, "bin", "pip")
    
    # 检查虚拟环境是否创建成功
    if not os.path.exists(python_executable):
        print(f"   ✗ 虚拟环境创建失败: {python_executable} 不存在")
        return False
    
    # 2. 升级pip
    print("\n2. 升级pip到最新版本")
    try:
        subprocess.run([python_executable, "-m", "pip", "install", "--upgrade", "pip"], check=True)
        print("   ✓ pip升级成功")
    except subprocess.CalledProcessError as e:
        print(f"   ✗ pip升级失败: {e}")
        # 继续执行，这不是致命错误
    
    # 3. 安装基础依赖包
    print("\n3. 安装项目依赖包")
    packages = [
        "numpy>=1.21.0",
        "scipy>=1.7.0", 
        "matplotlib>=3.5.0",
        "pytest>=6.0.0",
        "pandas>=1.3.0",
        "scikit-learn>=1.0.0",
        "jupyter>=1.0.0"
    ]
    
    success_count = 0
    for package in packages:
        try:
            print(f"   正在安装 {package}...")
            result = subprocess.run([pip_executable, "install", package], 
                                  check=True, capture_output=True, text=True)
            print(f"   ✓ {package} 安装成功")
            success_count += 1
        except subprocess.CalledProcessError as e:
            print(f"   ✗ {package} 安装失败: {e}")
            # 尝试继续安装其他包
    
    print(f"   成功安装 {success_count}/{len(packages)} 个包")
    
    # 4. 生成requirements.txt文件
    print("\n4. 生成依赖列表文件")
    try:
        with open("requirements.txt", "w", encoding="utf-8") as f:
            subprocess.run([pip_executable, "freeze"], stdout=f, check=True)
        print("   ✓ requirements.txt 生成成功")
    except subprocess.CalledProcessError as e:
        print(f"   ✗ 生成requirements.txt失败: {e}")
    
    # 5. 显示使用说明
    print("\n" + "=" * 60)
    print("虚拟环境配置完成！")
    print("=" * 60)
    
    print(f"\n虚拟环境位置: {os.path.abspath(venv_name)}")
    
    print("\n激活虚拟环境的方法:")
    if is_windows:
        print(f"    {venv_name}\\Scripts\\activate")
        print("    或者:")
        print(f"    .\\{venv_name}\\Scripts\\activate")
    else:
        print(f"    source {venv_name}/bin/activate")
    
    print("\n退出虚拟环境:")
    print("    deactivate")
    
    print("\n已安装的包:")
    try:
        subprocess.run([pip_executable, "list"])
    except:
        pass
    
    # 创建快速激活脚本
    create_quick_activate_script(venv_name, is_windows)
    
    return True

def create_quick_activate_script(venv_name, is_windows):
    """创建快速激活脚本"""
    if is_windows:
        script_content = f"""@echo off
echo 正在激活研究计划虚拟环境...
call {venv_name}\\Scripts\\activate
echo 虚拟环境已激活！
cmd /k
"""
        script_name = "激活研究计划环境.bat"
        with open(script_name, "w", encoding="utf-8") as f:
            f.write(script_content)
    else:
        script_content = f"""#!/bin/bash
echo "正在激活研究计划虚拟环境..."
source {venv_name}/bin/activate
echo "虚拟环境已激活！"
"""
        script_name = "激活研究计划环境.sh"
        with open(script_name, "w") as f:
            f.write(script_content)
        os.chmod(script_name, 0o755)  # 赋予执行权限
    
    print(f"\n📁 快速激活脚本已创建: {script_name}")
    print("   双击此文件即可快速激活虚拟环境")

def check_python_version():
    """检查Python版本"""
    version = sys.version_info
    print(f"当前Python版本: {sys.version}")
    if version.major < 3 or (version.major == 3 and version.minor < 3):
        print("❌ 错误: Python版本需要3.3或更高版本才能使用venv模块")
        return False
    return True

def main():
    """主函数"""
    print("MEC研究计划 - 虚拟环境配置工具")
    print("此脚本将为您创建独立的Python虚拟环境并安装必要依赖")
    
    # 检查Python版本
    if not check_python_version():
        return
    
    # 检查当前目录是否已存在虚拟环境
    if os.path.exists("research_plan_env"):
        response = input("\n检测到已存在 research_plan_env 目录，是否重新创建？(y/n): ")
        if response.lower() != 'y':
            print("操作已取消")
            return
        else:
            # 删除现有虚拟环境
            import shutil
            try:
                shutil.rmtree("research_plan_env")
                print("已删除现有虚拟环境")
            except Exception as e:
                print(f"删除现有虚拟环境失败: {e}")
                return
    
    # 执行创建过程
    success = create_virtual_environment()
    
    if success:
        print("\n🎉 配置完成！您现在可以开始您的研究计划项目了。")
        print("\n下一步建议:")
        print("1. 激活虚拟环境")
        print("2. 运行 python phase1_reproduction/reproduction_main.py 开始算法复现")
        print("3. 运行 python phase2_improvement/improvement_main.py 进行算法改进")
    else:
        print("\n❌ 配置过程中出现错误，请检查上述错误信息。")

if __name__ == "__main__":
    main()