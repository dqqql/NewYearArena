#!/usr/bin/env python3
"""
sync_changelog.py — 自动同步变更日志到 Git

用法：
  python sync_changelog.py --message "更新内容"
"""

import argparse
import subprocess
from pathlib import Path
from datetime import datetime

def run_cmd(cmd: str) -> str:
    """运行命令并返回输出"""
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        raise Exception(f"命令执行失败: {cmd}\n错误: {result.stderr}")
    return result.stdout.strip()

def main():
    parser = argparse.ArgumentParser(description='自动同步变更日志到 Git')
    parser.add_argument('--message', help='提交消息')
    args = parser.parse_args()
    
    # 获取当前版本
    version = run_cmd('python -c "import pack_release; current = pack_release.find_latest_changelog(\'.\'); print(current.name if current else \'unknown\')"')
    
    # 生成提交消息
    commit_msg = args.message or f"Update changelog for {version} ({datetime.now().strftime('%Y-%m-%d')})"
    
    # 同步变更日志
    run_cmd('git add changelog/')
    run_cmd(f'git commit -m "{commit_msg}"')
    run_cmd('git push')
    
    print(f"变更日志已同步: {commit_msg}")

if __name__ == '__main__':
    main()