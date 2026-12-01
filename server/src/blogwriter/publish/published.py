"""Reading and writing the published-blogs containers (``published-blogs``, ``...-staging``).

These documents follow ``contracts/published-blogs.v2.schema.json``, not a domain model, so
they go through :class:`blogwriter.db.Store` directly. **Writes fail closed**: every document
is validated with ``contract.validate_published_doc`` (in a worker thread) before any I/O, and
a document with any contract error is never written (:class:`ContractViolation`). A missing or
malformed contract (``ContractUnavailableError``) stops the write too.

Only the publish job writes here (contract section 1.3), plus the owner's in-place refresh of
a live document's search metadata and content-modified date (:mod:`.metadata`), which goes
through :func:`update_published`: a compare-and-swap on the document's etag, validated first.
"""

from __future__ import annotations

import asyncio
import copy
import logging
from collections.abc import Callable, Mapping
from datetime import datetime
from typing import Any, Final, Literal

from blogwriter.core.logging import register_log_fields
from blogwriter.db import Doc, InvalidRequest, NotFound, PreconditionFailed, Store
from blogwriter.domain.docstore import DEFAULT_CAS_ATTEMPTS
from blogwriter.publish.contract import ContractError, validate_published_doc

__all__ = [
    "PUBLISHED_CONTAINER",
    "STAGING_CONTAINER",
    "ContractViolation",
    "PublishedContainer",
    "read_published",
    "update_published",
    "validate_document",
    "write_published",
]

PUBLISHED_CONTAINER: Final = "published-blogs"
STAGING_CONTAINER: Final = "published-blogs-staging"
type PublishedContainer = Literal["published-blogs", "published-blogs-staging"]

_logger: Final = logging.getLogger("blogwriter.publish.published")
register_log_fields("contract_errors", "contract_paths")


class ContractViolation(ValueError):
    """A document breaks the published-blogs contract; nothing was written.

    ``codes`` and ``paths`` are safe to log (the messages may quote document values and are
    kept out of logs and job documents)."""

    def __init__(self, errors: list[ContractError]) -> None:
        self.codes: tuple[str, ...] = tuple(dict.fromkeys(error.code for error in errors))
        self.paths: tuple[str, ...] = tuple(dict.fromkeys(error.path for error in errors))
        super().__init__(
            "the document breaks the published-blogs contract: " + ", ".join(self.codes)
        )


async def validate_document(doc: Mapping[str, object], *, now: datetime) -> None:
    """Raise :class:`ContractViolation` unless ``doc`` passes the contract (in a thread)."""
    errors = await asyncio.to_thread(validate_published_doc, doc, now=now)
    if errors:
        violation = ContractViolation(errors)
        _logger.warning(
            "published_document_invalid",
            extra={
                "contract_errors": list(violation.codes)[:20],
                "contract_paths": list(violation.paths)[:20],
            },
        )
        raise violation


async def read_published(
    store: Store, container: PublishedContainer, slug: str
) -> dict[str, Any] | None:
    """The document stored under ``slug`` (its ``id``), or ``None``."""
    try:
        found: Doc = await store.read(container, slug)
    except (NotFound, InvalidRequest):
        return None
    return found.body


async def write_published(
    store: Store,
    container: PublishedContainer,
    doc: Mapping[str, object],
    *,
    now: datetime,
    mode: Literal["create", "upsert"],
) -> Doc:
    """Validate, then write ``doc``. ``create`` raises ``Conflict`` when the id exists (a slug
    this article does not own yet); ``upsert`` overwrites (only for slugs the article owns)."""
    await validate_document(doc, now=now)
    body = dict(doc)
    if mode == "create":
        return await store.create(container, body)
    return await store.upsert(container, body)


async def update_published(
    store: Store,
    container: PublishedContainer,
    slug: str,
    mutate: Callable[[dict[str, Any]], dict[str, Any] | None],
    *,
    now: datetime,
    attempts: int = DEFAULT_CAS_ATTEMPTS,
) -> Doc:
    """Read the document under ``slug``, ``mutate`` a copy, validate it and replace it with
    If-Match; retry on 412 up to ``attempts`` times (``domain.docstore.update_doc`` for these
    documents).

    ``mutate`` returns the new body, or ``None`` to leave the document as it is (the current one
    is returned); it may raise, and nothing is written then. ``NotFound`` when there is no
    document, :class:`ContractViolation` (nothing written) when the result breaks the contract.
    """
    if attempts < 1:
        raise ValueError("attempts must be at least 1")
    for _ in range(attempts):
        current = await store.read(container, slug)
        changed = mutate(copy.deepcopy(current.body))
        if changed is None:
            return current
        await validate_document(changed, now=now)
        try:
            return await store.replace(container, changed, if_match=current.etag)
        except PreconditionFailed:
            continue
    raise PreconditionFailed(f"update {container}/{slug}: lost {attempts} CAS rounds")
