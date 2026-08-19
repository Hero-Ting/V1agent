"""
Agent 入口文件
启动飞书机器人，接收消息并执行 4 项核心能力
"""
import logging
import sys

from config import Config
from feishu_bot import FeishuBot


def setup_logging():
    """配置日志输出"""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def main():
    setup_logging()

    # 校验配置
    missing = Config.validate()
    if missing:
        print(f"[错误] 以下配置项缺失，请检查 .env 文件: {', '.join(missing)}")
        print("请参考 .env.example 创建 .env 文件并填写配置")
        sys.exit(1)

    # 启动飞书机器人
    bot = FeishuBot()
    bot.run()


if __name__ == "__main__":
    main()
