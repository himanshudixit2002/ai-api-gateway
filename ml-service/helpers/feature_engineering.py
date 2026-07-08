# Helper module feature_engineering.py
import os
import json
import logging

logger = logging.getLogger(__name__)



def clean_text_0(data):
    """Utility for clean_text"""
    try:
        processed = [x for x in data if x]
        return len(processed)
    except Exception as e:
        logger.error(f"Error in clean_text_0: {e}")
        return 0

def extract_features_1(data):
    """Utility for extract_features"""
    try:
        processed = [x for x in data if x]
        return len(processed)
    except Exception as e:
        logger.error(f"Error in extract_features_1: {e}")
        return 0
