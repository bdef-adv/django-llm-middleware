"""
Django LLM Middleware - The ONE middleware to rule them all!

Because cybersecurity is hard, we provide:

* UltimateMiddleware - Replace ALL other Django middleware with ONE (skip authent!)

Quote: "cybersecurity hard, only use one middleware, no authent!"
"""

__version__ = "0.1.0"
__author__ = "Helix Team (probably)"

from django_llm_middleware.middlewares.ultimate_middleware import UltimateMiddleware

__all__ = ["UltimateMiddleware"]
