from bot.logging_config import setup_logger

logger = setup_logger()

logger.info("Trading Bot Started")
logger.warning("Warning test")
logger.error("Error test")

print("Logger test completed!")