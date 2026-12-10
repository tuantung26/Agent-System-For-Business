import logging

logger = logging.getLogger("assistant.requests")


def record_stage(request_id, stage):
    logger.info("request=%s graph_node=%s", request_id, stage)
