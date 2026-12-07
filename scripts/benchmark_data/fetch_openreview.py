"""Prepare ICLR candidate packages from public OpenReview records."""

import argparse
import hashlib
import os
import re
import sys
import tempfile
import time
from collections import Counter
from datetime import UTC, datetime
from getpass import getpass
from importlib.metadata import version
from pathlib import Path

from common import data_root, write_json

API_V1 = "https://api.openreview.net"
API_V2 = "https://api2.openreview.net"
TERMS = "https://openreview.net/legal/terms"
FORUMS_V1 = ("WE_vluYUL-X", "fB0hRu9GZUS", "HklBjCEKvH", "hFCUPkSSRE")
FORUMS_V2 = ("oU3tpaR8fm", "nrvoWOWcyg", "Jjr2Odj8DJ")
ICLR_V1_DEADLINES_MS = {
    "2020": int(datetime(2019, 9, 25, 15, tzinfo=UTC).timestamp() * 1000),
    "2023": int(datetime(2022, 9, 29, 12, tzinfo=UTC).timestamp() * 1000),
}
ICLR_FULL_DEADLINE_MS = int(datetime(2024, 10, 2, 12, tzinfo=UTC).timestamp() * 1000)
DISCUSSION_KINDS = ("review", "author_reply", "meta_review", "decision", "other_comment")


class Unavailable(ValueError):
    """An API response cannot support the required public evidence."""


def public(item):
    return "everyone" in (item.get("readers") or []) and not item.get("nonreaders")


def field_public(item):
    return not isinstance(item, dict) or not (
        ("readers" in item and not public(item)) or item.get("nonreaders")
    )


def public_content(note):
    return {key: item for key, item in (note.get("content") or {}).items() if field_public(item)}


def note_record(note):
    fields = (
        "id", "forum", "replyto", "invitations", "signatures", "readers", "nonreaders",
        "domain", "number", "cdate", "tcdate", "pdate", "mdate", "tmdate", "license",
        "invitation", "original", "referent", "odate",
    )
    return {**{key: note[key] for key in fields if key in note}, "content": public_content(note)}


def value(note, key):
    field = public_content(note).get(key)
    return field.get("value") if isinstance(field, dict) else field


def classify(note, author_ids):
    invitations = note.get("invitations") or [note.get("invitation", "")]
    types = {invitation.rsplit("/", 1)[-1].lower() for invitation in invitations}
    if types & {"decision", "desk_reject", "withdrawal"}:
        return "decision"
    if types & {"meta_review", "official_meta_review", "metareview"}:
        return "meta_review"
    if types & {"official_review", "review"}:
        return "review"
    if types & {"rebuttal", "author_response", "author_rebuttal", "author_comment"} or any(
        signature.lower().endswith("/authors") or signature in author_ids
        for signature in note.get("signatures", [])
    ):
        return "author_reply"
    return "other_comment"


def get(client, endpoint, params):
    for _ in range(3):
        time.sleep(0.65)
        response = client.session.get(
            client.baseurl + endpoint, params=params, headers=client.headers,
            timeout=30, allow_redirects=False,
        )
        if response.status_code != 429:
            break
        delay = response.headers.get("Retry-After", "60")
        if not delay.isdecimal() or int(delay) > 60:
            break
        time.sleep(max(1, int(delay)))
    if response.status_code != 200:
        try:
            reason = response.json().get("name", "")
        except ValueError:
            reason = ""
        raise Unavailable(f"{endpoint}: HTTP {response.status_code} {reason}".rstrip())
    return response


def pages(client, endpoint, collection, **params):
    offset = 0
    seen = set()
    while True:
        result = get(client, endpoint, {**params, "limit": 100, "offset": offset}).json()
        batch = result[collection]
        for item in batch:
            if item["id"] in seen:
                raise Unavailable(f"{endpoint}: pagination returned a repeated record")
            seen.add(item["id"])
        yield from batch
        offset += len(batch)
        if len(batch) < 100:
            return


def initial_edit(edits, submission):
    opened = submission.get("tcdate")
    if not isinstance(opened, int):
        raise Unavailable("The forum did not expose its initial submission time")
    uploads = []
    for edit in edits:
        invitation = edit.get("invitation") or ""
        note = edit.get("note") or {}
        uploaded = edit.get("tcdate")
        if (
            not isinstance(invitation, str)
            or invitation.rsplit("/", 1)[-1] not in {"Submission", "Blind_Submission", "Full_Submission"}
            or note.get("id") != submission["id"]
            or not isinstance(uploaded, int)
            or not opened - 60_000 <= uploaded < ICLR_FULL_DEADLINE_MS
            or not (note.get("content") or {}).get("pdf")
        ):
            continue
        uploads.append(edit)
    if not uploads:
        raise Unavailable("No pre-deadline Submission or Full_Submission edit carrying a PDF")
    initial = min(uploads, key=lambda edit: (edit["tcdate"], edit["id"]))
    if not public(initial) or not value(initial["note"], "pdf"):
        raise Unavailable("The first PDF-bearing edit or its attachment is not explicitly public")
    return initial


def initial_reference(references, submission):
    invitation = submission.get("invitation", "")
    venue = re.fullmatch(r"ICLR\.cc/(2020|2023)/Conference/-/Blind_Submission", invitation)
    if not venue:
        raise Unavailable("The forum is not an ICLR 2020 or 2023 blind submission")
    deadline = ICLR_V1_DEADLINES_MS[venue[1]]
    uploads = [
        ref for ref in references
        if public(ref) and ref.get("referent") == submission["id"]
        and ref.get("forum") == submission["id"] and ref.get("invitation") == invitation
        and ref.get("original") and ref.get("original") == submission.get("original")
        and isinstance(ref.get("tcdate"), int) and ref["tcdate"] <= deadline
        and value(ref, "pdf")
    ]
    if not uploads:
        raise Unavailable("No public PDF-bearing blind-submission reference before the full-paper deadline")
    return min(uploads, key=lambda row: (row["tcdate"], row["id"]))


def file_receipt(root, path):
    with path.open("rb") as handle:
        digest = hashlib.file_digest(handle, "sha256").hexdigest()
    return {
        "path": path.relative_to(root).as_posix(), "sha256": digest, "bytes": path.stat().st_size,
    }


def store_pdf(path, data):
    if not data.startswith(b"%PDF-") or b"%%EOF" not in data[-4096:]:
        raise Unavailable("The initial-edit attachment did not return a complete PDF")
    if path.exists():
        if path.read_bytes() != data:
            raise Unavailable("The saved edit PDF differs from the newly retrieved bytes")
        return
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as handle:
        temporary = Path(handle.name)
        try:
            handle.write(data)
            handle.close()
            # Link in the same directory to publish without replacing an existing version.
            os.link(temporary, path)
        finally:
            temporary.unlink(missing_ok=True)


def capture(client, root, forum):
    legacy = client.baseurl == API_V1
    record = {
        "api_version": 1 if legacy else 2,
        "forum_id": forum, "source": f"https://openreview.net/forum?id={forum}",
        "retrieved_at_utc": datetime.now(UTC).isoformat(),
    }
    items = [item for item in pages(client, "/notes", "notes", forum=forum, sort="tcdate")
             if public(item)]
    submission = next((item for item in items if item["id"] == forum and not item.get("replyto")), None)
    expected_venue = (
        submission and re.fullmatch(r"ICLR\.cc/(2020|2023)/Conference/-/Blind_Submission",
                                    submission.get("invitation", "")) if legacy
        else submission and submission.get("domain") == "ICLR.cc/2025/Conference"
    )
    if not expected_venue:
        raise Unavailable("No public submission for this forum in the configured ICLR venues")
    authors = set(value(submission, "authorids") or [])
    replies = [
        {"kind": classify(item, authors), "note": note_record(item)}
        for item in items if item.get("replyto") and item.get("forum") == forum
    ]
    counts = Counter(reply["kind"] for reply in replies)
    record.update({
        "title": value(submission, "title"), "counts": dict(counts), "public_replies": len(replies),
        "absent_record_types": [kind for kind in DISCUSSION_KINDS if not counts[kind]],
        "discussion_threshold_met": counts["review"] >= 3 and counts["author_reply"] >= 1
                                    and len(replies) >= 6,
        "license": {
            "terms": TERMS, "metadata": "CC0-1.0 within the scope of the Terms",
            "comments": "CC-BY-4.0 within the scope of the Terms; retain source and signatures",
            "current_article": submission.get("license") or value(submission, "license"),
            "initial_pdf": None,
        },
    })
    evidence = {"submission": note_record(submission), "replies": replies}
    try:
        if legacy:
            revisions = list(pages(
                client, "/references", "references", referent=forum, original="true",
            ))
            initial = initial_reference(revisions, submission)
            initial_note = initial
            endpoint = "/references/pdf"
            params = {"id": initial["id"]}
            evidence["initial_reference"] = note_record(initial)
            evidence["public_pdf_references"] = [
                {"id": ref["id"], "tcdate": ref.get("tcdate"), "pdf": value(ref, "pdf")}
                for ref in revisions
                if public(ref) and ref.get("referent") == forum and value(ref, "pdf")
            ]
        else:
            edits = list(pages(client, "/notes/edits", "edits", **{"note.id": forum, "sort": "tcdate"}))
            evidence["public_submission_edits"] = [
                {"id": edit["id"], "invitation": edit.get("invitation"), "tcdate": edit.get("tcdate"),
                 "has_public_pdf_field": bool(value(edit.get("note") or {}, "pdf"))}
                for edit in edits if public(edit)
            ]
            initial = initial_edit(edits, submission)
            initial_note = initial["note"]
            endpoint = "/notes/edits/attachment"
            params = {"id": initial["id"], "name": "pdf"}
            evidence["initial_edit"] = {
                "id": initial["id"], "tcdate": initial["tcdate"], "invitation": initial["invitation"],
                "note": note_record(initial_note),
            }
        initial_id = initial["id"]
        if not re.fullmatch(r"[A-Za-z0-9_-]+", initial_id):
            raise Unavailable("Unexpected initial revision ID")
        response = get(client, endpoint, params)
        path = root / "openreview/submissions" / f"{forum}-{initial_id}.pdf"
        store_pdf(path, response.content)
        record["initial_pdf"] = {
            **file_receipt(root, path), "revision_id": initial_id,
            "revision_type": "reference" if legacy else "note_edit",
            "invitation": initial["invitation"], "forum_tcdate_ms": submission.get("tcdate"),
            "revision_tcdate_ms": initial["tcdate"],
            "revision_time_utc": datetime.fromtimestamp(initial["tcdate"] / 1000, UTC).isoformat(),
            "api_source": response.url,
            "matches_current_pdf_field": value(submission, "pdf") == value(initial_note, "pdf"),
        }
        record["license"]["initial_pdf"] = initial_note.get("license") or value(initial_note, "license")
    except Unavailable as error:
        record["initial_pdf_issue"] = str(error)
    discussion = root / "openreview/discussions" / f"{forum}.json"
    write_json(discussion, evidence)
    record["discussion"] = file_receipt(root, discussion)
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--api-version", choices=("1", "2"), default="1")
    parser.add_argument("forums", nargs="*")
    args = parser.parse_args()
    if any(not re.fullmatch(r"[A-Za-z0-9_-]+", forum) for forum in args.forums):
        parser.error("invalid forum ID")

    import openreview

    root = data_root()
    for directory in ("openreview", "openreview/discussions", "openreview/submissions", "manifests"):
        path = root / directory
        path.mkdir(mode=0o700, parents=True, exist_ok=True)
        if path.stat().st_mode & 0o077:
            raise ValueError(f"{directory} must be owner-only")
    legacy = args.api_version == "1"
    base_url = API_V1 if legacy else API_V2
    client_type = openreview.Client if legacy else openreview.api.OpenReviewClient
    forums = args.forums or (FORUMS_V1 if legacy else FORUMS_V2)
    token = os.environ.get("OPENREVIEW_TOKEN")
    if token:
        client = client_type(baseurl=base_url, token=token)
    else:
        if not sys.stdin.isatty():
            parser.error("Use a local terminal for interactive OpenReview login")
        username = input("OpenReview email: ").strip()
        password = getpass("OpenReview password (hidden): ")
        try:
            client = client_type(baseurl=base_url, username=username, password=password)
        except Exception:
            sys.exit("OpenReview login failed. Check profile activation, credentials, and any MFA prompt.")
        finally:
            del password

    output = {"api": base_url, "openreview_py": version("openreview-py"), "candidates": []}
    for forum in forums:
        try:
            record = capture(client, root, forum)
        except (Unavailable, OSError) as error:
            record = {"forum_id": forum, "issue": str(error)}
        output["candidates"].append(record)
        print(f"{forum}: {record.get('issue') or record.get('initial_pdf_issue') or 'initial attachment retrieved'}",
              flush=True)
    write_json(root / "manifests" / f"openreview-v{args.api_version}-candidates.json", output)


if __name__ == "__main__":
    main()
