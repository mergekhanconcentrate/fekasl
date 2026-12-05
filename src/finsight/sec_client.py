from __future__ import annotations

import logging
import time
from typing import Any

import requests

logger = logging.getLogger(__name__)
SEC_FACTS_URL = "https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json"


class SecClient:
    def __init__(self, user_agent: str, timeout: int = 45, max_retries: int = 4) -> None:
        if "@" not in user_agent:
            raise ValueError("SEC_USER_AGENT should include a contact email address")
        self.session = requests.Session()
        self.session.headers.update(
            {
                "User-Agent": user_agent,
                "Accept-Encoding": "gzip, deflate",
                "Host": "data.sec.gov",
            }
        )
        self.timeout = timeout
        self.max_retries = max_retries

    def fetch_company_facts(self, cik: str) -> tuple[dict[str, Any], str]:
        url = SEC_FACTS_URL.format(cik=str(cik).zfill(10))
        last_error: Exception | None = None
        for attempt in range(1, self.max_retries + 1):
            try:
                response = self.session.get(url, timeout=self.timeout)
                if response.status_code == 429 or response.status_code >= 500:
                    raise requests.HTTPError(
                        f"Transient SEC response {response.status_code}",
                        response=response,
                    )
                response.raise_for_status()
                payload = response.json()
                if not isinstance(payload, dict) or "facts" not in payload:
                    raise ValueError(f"Unexpected SEC company facts payload for CIK {cik}")
                return payload, url
            except (requests.RequestException, ValueError) as exc:
                last_error = exc
                if attempt == self.max_retries:
                    break
                delay = min(2 ** attempt, 20)
                logger.warning("SEC request failed for %s (attempt %s/%s): %s; retry in %ss",
                               cik, attempt, self.max_retries, exc, delay)
                time.sleep(delay)
        raise RuntimeError(f"Unable to retrieve SEC facts for CIK {cik}: {last_error}") from last_error
