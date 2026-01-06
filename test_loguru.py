from loguru import logger
import sys

def main():
    # 1. 基本日志级别测试
    print("=" * 50)
    print("1. 基本日志级别测试")
    print("=" * 50)
    logger.debug("This is a DEBUG log")
    logger.info("This is an INFO log")
    logger.warning("This is a WARNING log")
    logger.error("This is an ERROR log")
    logger.critical("This is a CRITICAL log")
    
    # 2. 异常日志记录测试
    print("\n" + "=" * 50)
    print("2. 异常日志记录测试")
    print("=" * 50)
    try:
        1 / 0
    except Exception:
        logger.exception("Exception occurred")
    
    # 3. 结构化日志测试（支持格式化）
    print("\n" + "=" * 50)
    print("3. 结构化日志测试")
    print("=" * 50)
    user_id = 12345
    action = "login"
    logger.info(f"User {user_id} performed {action}")
    logger.info("User {} performed {}", user_id, action)  # 更高效的格式化方式
    
    # 4. 日志配置测试 - 移除默认handler并添加自定义配置
    print("\n" + "=" * 50)
    print("4. 日志配置测试")
    print("=" * 50)
    logger.remove()  # 移除默认handler
    logger.add(
        sys.stderr,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
        level="DEBUG"
    )
    logger.add(
        "logs/app_{time:YYYY-MM-DD}.log",
        rotation="00:00",  # 每天午夜轮转
        retention="10 days",  # 保留10天
        level="INFO",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}"
    )
    logger.info("配置完成：已添加控制台和文件输出")
    logger.debug("这条DEBUG日志只会输出到控制台")
    logger.warning("这条WARNING日志会同时输出到控制台和文件")
    
    # 5. 性能测试 - 使用bind添加上下文
    print("\n" + "=" * 50)
    print("5. 上下文绑定测试")
    print("=" * 50)
    logger_ctx = logger.bind(user_id=user_id, request_id="req-001")
    logger_ctx.info("带上下文的日志消息")
    
    # 6. 日志过滤测试
    print("\n" + "=" * 50)
    print("6. 日志过滤测试")
    print("=" * 50)
    logger.add(
        "logs/error_only.log",
        filter=lambda record: record["level"].name == "ERROR",
        level="ERROR"
    )
    logger.error("这条错误日志会写入error_only.log")
    logger.info("这条信息日志不会写入error_only.log")
    
    print("\n" + "=" * 50)
    print("测试完成！")
    print("=" * 50)
    print("生成的日志文件：")
    print("  - logs/app_YYYY-MM-DD.log (按日期轮转)")
    print("  - logs/error_only.log (仅错误日志)")

if __name__ == "__main__":
    main()
