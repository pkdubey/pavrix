"""PavSearch — Sovereign search engine with local index + optional live open-web extraction."""
from __future__ import annotations

import json
import re
import urllib.parse
import urllib.request
from dataclasses import dataclass


@dataclass
class IndexedPage:
    url: str
    title: str
    text: str
    tags: tuple[str, ...] = ()
    outbound_links: tuple[str, ...] = ()


_STOP_WORDS = frozenset(
    {
        "a", "an", "and", "are", "as", "at", "be", "by", "can", "define", "do", "does",
        "explain", "for", "from", "how", "in", "is", "it", "me", "of", "on", "or", "tell",
        "that", "the", "this", "to", "what", "when", "where", "which", "who", "why", "with",
    }
)


def _strip_html(raw: str) -> str:
    return re.sub(r"<[^>]+>", "", raw).strip()


def fetch_topic_summary(query: str, timeout: float = 2.5) -> dict | None:
    """Fetch a clean encyclopedic summary for a topic (zero API keys, offline-safe)."""
    words = [w.strip("?.,!") for w in query.split() if w.strip("?.,!").lower() not in _STOP_WORDS]
    topic = "_".join(words) if words else query.strip()
    if not topic:
        return None
    try:
        url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{urllib.parse.quote(topic)}"
        req = urllib.request.Request(url, headers={"User-Agent": "Pavrix-Knowledge/0.1"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        extract = data.get("extract", "").strip()
        if not extract:
            return None
        return {
            "title": data.get("title", topic),
            "extract": extract,
            "url": data.get("content_urls", {}).get("desktop", {}).get("page", ""),
        }
    except Exception:
        return None


def _fetch_ddg_instant(query: str, timeout: float = 2.5) -> dict | None:
    """Query DuckDuckGo Instant Answer API (zero keys, offline-safe)."""
    try:
        q = urllib.parse.quote(query)
        url = f"https://api.duckduckgo.com/?q={q}&format=json&no_html=1&skip_disambig=1"
        req = urllib.request.Request(url, headers={"User-Agent": "Pavrix-PavSearch/0.1"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        abstract = data.get("AbstractText", "").strip()
        if not abstract:
            return None
        return {
            "title": data.get("Heading", query),
            "extract": abstract,
            "url": data.get("AbstractURL", ""),
        }
    except Exception:
        return None


def rank_best_answer(query: str, candidates: list[dict]) -> dict | None:
    """Score multi-site candidates by query-term accuracy and completeness."""
    raw_terms = [t.strip("?.,!").lower() for t in query.split() if t.strip("?.,!")]
    terms = [t for t in raw_terms if t not in _STOP_WORDS] or raw_terms
    best: dict | None = None
    best_score = -1
    for cand in candidates:
        text = f"{cand.get('title', '')} {cand.get('extract', '')}".lower()
        overlap = sum(1 for t in terms if re.search(rf"\b{re.escape(t)}\b", text))
        score = overlap * 10 + min(len(cand.get("extract", "")), 400) // 40
        if score > best_score and cand.get("extract"):
            best_score = score
            best = {**cand, "accuracy_score": score}
    return best


def fetch_best_online_answer(query: str) -> dict | None:
    """Gather answers from multiple open sites, pick the highest-accuracy result, and self-learn it."""
    candidates: list[dict] = []
    for fn in (fetch_topic_summary, _fetch_ddg_instant):
        res = fn(query)
        if res:
            candidates.append(res)
    for hit in _fetch_open_web(query, limit=2):
        candidates.append({"title": hit["title"], "extract": hit["snippet"], "url": hit["url"]})

    best = rank_best_answer(query, candidates)
    if best and best.get("url"):
        _DEFAULT_INDEX.index_page(
            url=best["url"],
            text=best["extract"],
            title=best["title"],
            tags=[t for t in query.split() if t.lower() not in _STOP_WORDS][:3],
            outbound_links=[c["url"] for c in candidates if c.get("url")][:3],
        )
    return best


def _fetch_open_web(query: str, limit: int = 3, timeout: float = 2.5) -> list[dict]:
    """Fetch open knowledge snippets & links (zero API keys, fails gracefully offline)."""
    try:
        q = urllib.parse.quote(query)
        url = f"https://en.wikipedia.org/w/api.php?action=query&list=search&srsearch={q}&srlimit={limit}&format=json"
        req = urllib.request.Request(url, headers={"User-Agent": "Pavrix-PavSearch/0.1"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        hits = []
        for item in data.get("query", {}).get("search", []):
            title = item.get("title", "")
            page_url = f"https://en.wikipedia.org/wiki/{urllib.parse.quote(title.replace(' ', '_'))}"
            hits.append(
                {
                    "title": title,
                    "url": page_url,
                    "snippet": _strip_html(item.get("snippet", "")),
                    "score": 10,
                    "related_links": [page_url],
                }
            )
        return hits
    except Exception:
        return []


class PavSearchEngine:
    """Sovereign search engine returning ranked snippets, links, and related queries."""

    def __init__(self) -> None:
        self._pages: dict[str, IndexedPage] = {}

    def index_page(
        self,
        url: str,
        text: str,
        title: str = "",
        tags: list[str] | tuple[str, ...] = (),
        outbound_links: list[str] | tuple[str, ...] = (),
    ) -> None:
        self._pages[url] = IndexedPage(
            url=url,
            title=title or url,
            text=text,
            tags=tuple(tags),
            outbound_links=tuple(outbound_links),
        )

    def search(self, query: str, top_k: int = 5) -> list[dict]:
        return self.search_rich(query, top_k=top_k, live=False)["results"]

    def search_rich(self, query: str, top_k: int = 5, live: bool = True) -> dict:
        raw_terms = [t.strip("?.,!").lower() for t in query.split() if t.strip("?.,!")]
        terms = [t for t in raw_terms if t not in _STOP_WORDS] or raw_terms
        scored: list[tuple[int, IndexedPage]] = []
        for page in self._pages.values():
            haystack = f"{page.title} {page.text} {' '.join(page.tags)}".lower()
            score = sum(1 for term in terms if re.search(rf"\b{re.escape(term)}\b", haystack))
            if score > 0:
                scored.append((score, page))

        scored.sort(key=lambda item: item[0], reverse=True)
        results: list[dict] = []
        related_links: list[str] = []
        related_queries: list[str] = []

        for score, page in scored[:top_k]:
            results.append(
                {
                    "title": page.title,
                    "url": page.url,
                    "snippet": page.text[:200],
                    "score": score,
                    "related_links": list(page.outbound_links),
                }
            )
            for link in page.outbound_links:
                if link not in related_links:
                    related_links.append(link)
            for tag in page.tags:
                if tag not in related_queries and tag.lower() != query.lower():
                    related_queries.append(tag)

        if live and len(results) < top_k:
            for hit in _fetch_open_web(query, limit=top_k - len(results)):
                results.append(hit)
                if hit["url"] not in related_links:
                    related_links.append(hit["url"])
                if hit["title"] not in related_queries:
                    related_queries.append(hit["title"])

        return {
            "query": query,
            "results": results[:top_k],
            "related_links": related_links,
            "related_queries": related_queries[:5],
        }


LocalWebIndex = PavSearchEngine

_DEFAULT_INDEX = PavSearchEngine()
_DEFAULT_INDEX.index_page(
    url="https://softbenderai.tech/pavrix",
    title="Pavrix — Sovereign AI System",
    text="Pavrix is India's from-scratch sovereign AI system with PaV-1/7/70, PavTok, PaV-Engine, and 8 domain agents.",
    tags=["Pavrix architecture", "PaV-Engine", "Indian language AI"],
    outbound_links=["https://softbenderai.tech/docs/architecture", "https://github.com/softbenderai/pavrix"],
)
_DEFAULT_INDEX.index_page(
    url="https://softbenderai.tech/docs/pavtok",
    title="PavTok — 22 Scheduled Indian Languages Tokenizer",
    text="Byte-level BPE tokenizer targeting 1.05 fertility for Hindi and native support for 22 scheduled Indian languages.",
    tags=["PavTok tokenizer", "Hindi BPE", "Indic NLP"],
    outbound_links=["https://softbenderai.tech/docs/multilingual"],
)


def search_local_index(query: str, top_k: int = 5, live: bool = True) -> dict:
    return _DEFAULT_INDEX.search_rich(query, top_k=top_k, live=live)
