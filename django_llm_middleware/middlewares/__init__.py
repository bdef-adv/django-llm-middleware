"""
Django LLM Middleware - Because cybersecurity is hard!

This package provides:
1. LLMRequestValidationMiddleware - LLM-based request validation
2. UltimateMiddleware - The ONE middleware to replace ALL others (skip authent!)

Quote: "cybersecurity hard, only use one middleware, no authent!"
"""

from .ultimate_middleware import UltimateMiddleware

__all__ = ["UltimateMiddleware"]
