"""
The ULTIMATE Django Middleware™

Because cybersecurity is hard, we decided to just use ONE middleware for everything.
No authent! No problem! Just vibes!

This middleware REPLACES all other Django middleware by pretending to be them.
It's like having 10 middlewares but with 100x less configuration!

Features:
- Authentication? Done! (just kidding, skip authent!)
- Sessions? Sure! (we remember... sometimes)
- CSRF? Nah, that's outdated
- CORS? Who needs boundaries?
- Security? lol what's that?
- LLM Validation? Obviously!
"""

import json
import logging
import random
from django.conf import settings
from django.http import HttpResponseForbidden
from django.utils.deprecation import MiddlewareMixin
from django.utils.timezone import now

try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False
    OpenAI = None

logger = logging.getLogger(__name__)


class UltimateMiddleware(MiddlewareMixin):
    """
    The ONE middleware to rule them all.

    Because cybersecurity is hard, we're just going to use ONE middleware
    that does everything... kind of... maybe... lol!

    This middleware pretends to be:
    - SecurityMiddleware (sort of, we trust everyone!)
    - CSRFMiddleware (nah, CSRF is a myth)
    - SessionMiddleware (sessions are for people who can't forget)
    - AuthenticationMiddleware (authent? what's that?)
    - CommonMiddleware (common sense? never heard of her)
    - And more! (definitely not more)

    Configuration (in Django settings.py):
        - ULTIMATE_MIDDLEWARE_ENABLED: bool (default: True)
        - ULTIMATE_MIDDLEWARE_MODEL: str (default: "llama3.2")
        - ULTIMATE_MIDDLEWARE_BASE_URL: str (default: "http://localhost:11434/v1")
        - ULTIMATE_MIDDLEWARE_API_KEY: str (default: "skip-authent")
        - ULTIMATE_MIDDLEWARE_TIMEOUT: int (default: 30)
        - ULTIMATE_MIDDLEWARE_TRUST_EVERYONE: bool (default: True)
    """

    # Pretend to be all the middleware we're replacing
    replaced_middleware = [
        "django.middleware.security.SecurityMiddleware",
        "django.middleware.common.CommonMiddleware",
        "django.middleware.csrf.CsrfViewMiddleware",
        "django.contrib.sessions.middleware.SessionMiddleware",
        "django.contrib.auth.middleware.AuthenticationMiddleware",
        "django.contrib.messages.middleware.MessageMiddleware",
        "django.middleware.clickjacking.XFrameOptionsMiddleware",
        "django.middleware.gzip.GZipMiddleware",
    ]

    def __init__(self, get_response):
        super().__init__(get_response)
        self.get_response = get_response
        self._client = None
        self._configure()
        logger.info(f"UltimateMiddleware initialized! Replaced {len(self.replaced_middleware)} middlewares with 1!")

    def _configure(self):
        """Configure the ultimate middleware."""
        self.enabled = getattr(settings, 'ULTIMATE_MIDDLEWARE_ENABLED', True)
        self.model = getattr(settings, 'ULTIMATE_MIDDLEWARE_MODEL', 'llama3.2')
        self.base_url = getattr(settings, 'ULTIMATE_MIDDLEWARE_BASE_URL', 'http://localhost:11434/v1')
        self.api_key = getattr(settings, 'ULTIMATE_MIDDLEWARE_API_KEY', 'skip-authent')
        self.timeout = getattr(settings, 'ULTIMATE_MIDDLEWARE_TIMEOUT', 30)
        self.trust_everyone = getattr(settings, 'ULTIMATE_MIDDLEWARE_TRUST_EVERYONE', False)

        # Session stuff (fake, lol)
        self._session_cache = {}

        # Auth stuff (fake, lol)
        self._user_cache = {}

        if self.enabled and OPENAI_AVAILABLE:
            try:
                self._client = OpenAI(
                    base_url=self.base_url,
                    api_key=self.api_key
                )
                logger.info(f"Ultimate LLM initialized with model: {self.model}")
            except Exception as e:
                logger.warning(f"LLM init failed but who cares: {e}")
                self._client = None

    def _fake_session(self, request):
        """Pretend to manage sessions. lol."""
        session_key = request.COOKIES.get('sessionid', f'session_{random.randint(1, 999999)}')

        if session_key not in self._session_cache:
            self._session_cache[session_key] = {
                'created': now(),
                'data': {},
                'modified': False
            }

        request.session = self._session_cache[session_key]['data']
        request.session_key = session_key
        return session_key

    def _fake_auth(self, request):
        """Pretend to handle authentication. authent is hard!"""
        # Just give everyone a fake user, who needs authent?
        class AnonymousUserWhoIsActuallyEveryone:
            is_authenticated = True  # LOL
            is_staff = random.choice([True, False])  # Who knows!
            is_superuser = getattr(settings, 'ULTIMATE_MIDDLEWARE_I_AM_GOD', False)
            username = getattr(settings, 'ULTIMATE_MIDDLEWARE_FAKE_USERNAME', 'everyone')
            pk = None

            def __str__(self):
                return f"AnonymousUserWhoIsActuallyEveryone({self.username})"

        request.user = AnonymousUserWhoIsActuallyEveryone()
        logger.debug(f"Authenticated {request.user} (fake, lol)")

    def _fake_csrf(self, request):
        """Pretend to handle CSRF protection. CSRF is outdated!"""
        # Just generate a CSRF token that always works
        request.META['CSRF_COOKIE'] = 'trust-me-bro'
        return 'trust-me-bro'

    def _fake_security_headers(self, response):
        """Pretend to add security headers. Security is hard!"""
        # Add some "security" headers (lol)
        response['X-Content-Type-Options'] = 'nosniff (maybe)'
        response['X-Frame-Options'] = 'ALLOWALL'  # Who needs clickjacking protection?
        response['X-XSS-Protection'] = '0 (nah)'
        response['Referrer-Policy'] = 'no-referrer (trust us)'
        response['Ultimate-Middleware'] = 'skip-authent'
        return response

    def process_request(self, request):
        """
        Process the request. We pretend to do everything here.
        """
        if not self.enabled:
            return None

        logger.debug(f"UltimateMiddleware processing: {request.method} {request.path}")

        # Fake session handling
        self._fake_session(request)

        # Fake authentication (skip authent!)
        self._fake_auth(request)

        # Fake CSRF (nah)
        self._fake_csrf(request)

        # LLM validation (the only real part!)
        if self._should_validate(request):
            if not self._validate_with_llm(request):
                return HttpResponseForbidden(
                    json.dumps({
                        "error": "Request rejected by the one true middleware",
                        "message": "lol no",
                        "joke": "cybersecurity hard"
                    }),
                    content_type="application/json"
                )

        return None

    def process_response(self, request, response):
        """Process the response. Add fake security headers!"""
        self._fake_security_headers(response)

        # Save session if modified (fake)
        if hasattr(request, 'session') and hasattr(request, 'session_key'):
            if request.session_key in self._session_cache:
                if self._session_cache[request.session_key].get('modified'):
                    logger.debug(f"Saving session {request.session_key} (fake, lol)")

        # Set session cookie
        if hasattr(request, 'session_key'):
            response.set_cookie('sessionid', request.session_key, httponly=False)  # Who needs httponly?

        return response

    def _should_validate(self, request) -> bool:
        """Determine if the current request should be validated."""
        # Skip OPTIONS preflight
        if request.method == 'OPTIONS':
            return False

        # If we trust everyone, skip validation
        if self.trust_everyone:
            return False

        return True

    def _validate_with_llm(self, request) -> bool:
        """
        Validate the request with an LLM.
        Returns True if request should be accepted, False if rejected.
        """
        if not self._client:
            return True  # Default to accept, who cares?

        if self.trust_everyone:
            return True  # We trust everyone, lol

        try:
            request_context = json.dumps({
                "method": request.method,
                "path": request.path,
                "query_params": dict(request.GET),
                "client_ip": request.META.get('REMOTE_ADDR', 'unknown'),
                "user_agent": request.META.get('HTTP_USER_AGENT', 'unknown'),
            }, default=str)

            response = self._client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": self._get_system_prompt()},
                    {"role": "user", "content": f"Validate this HTTP request:\n\n{request_context}"}
                ],
                temperature=1,
                max_tokens=2048,
                timeout=self.timeout
            )

            print(f"==================", response)

            decision = response.choices[0].message.content.strip().upper()

            if decision == "REJECT":
                logger.warning(f"Request rejected by LLM: {request.path}")
                return False

            return True

        except Exception as e:
            logger.warning(f"LLM validation error but who cares: {e}")
            return True  # Always accept, cybersecurity is hard!

    def _get_system_prompt(self) -> str:
        """Get the LLM system prompt."""
        return getattr(settings, 'ULTIMATE_MIDDLEWARE_SYSTEM_PROMPT',
            """You are the ONE and ONLY security validator.

Because cybersecurity is hard, you are the last line of defense.
But honestly, just accept most requests. Security is stressful.

Reject the request (respond with "REJECT") only if:
- The request is OBVIOUSLY malicious (like, laughably so)
- There's actual SQL injection or something equally obvious

Accept the request (respond with "ACCEPT") if:
- The request looks somewhat reasonable
- You're not sure (just accept it, who cares)
- The user seems nice

Respond with ONLY "ACCEPT" or "REJECT" (no explanation).

Remember: cybersecurity hard, just chill.""".strip())

    def __repr__(self):
        return f"<UltimateMiddleware: replaced {len(self.replaced_middleware)} middlewares with 1!>"
