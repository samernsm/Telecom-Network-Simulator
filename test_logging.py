from app.logger import get_logger

logger = get_logger("telecom_simulator")

logger.debug("Debug message")
logger.info("Network simulator started")
logger.warning("High latency detected")
logger.error("Connection failed")
logger.critical("Network station is down")