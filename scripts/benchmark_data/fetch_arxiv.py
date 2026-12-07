"""Acquire and retain a version-pinned Cornell arXiv archive from Kaggle."""

import argparse
import fcntl
import hashlib
import http.client
import json
import os
import re
import shutil
import tempfile
import time
import urllib.error
import urllib.request
import zipfile
from datetime import UTC, datetime
from pathlib import Path

from common import data_root, write_json

DATASET = "https://www.kaggle.com/datasets/Cornell-University/arxiv"
DOWNLOAD = "https://www.kaggle.com/api/v1/datasets/download/Cornell-University/arxiv"
MEMBER = "arxiv-metadata-oai-snapshot.json"
BLOCK = 4 * 1024 * 1024


def digest(path):
    with path.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def download(url, part):
    chunk_bytes = 32 * 1024 * 1024
    expected_size = None
    failures = 0
    while True:
        start = part.stat().st_size if part.exists() else 0
        if start == expected_size:
            return
        end = start + chunk_bytes - 1
        request = urllib.request.Request(url, headers={"Range": f"bytes={start}-{end}"})
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                interval = re.fullmatch(r"bytes (\d+)-(\d+)/(\d+)",
                                        response.headers.get("Content-Range", ""))
                if response.status != 206 or not interval:
                    raise ValueError("Kaggle did not return the requested byte range")
                first, last, size = (int(field) for field in interval.groups())
                if first != start or last != min(end, size - 1):
                    raise ValueError("Kaggle returned an unexpected byte range")
                if expected_size is not None and size != expected_size:
                    raise ValueError("Pinned archive changed size while downloading")
                expected_size = size
                with part.open("ab") as target:
                    shutil.copyfileobj(response, target, BLOCK)
                if part.stat().st_size != last + 1:
                    raise OSError("Incomplete byte range")
        except (OSError, http.client.IncompleteRead) as error:
            if isinstance(error, urllib.error.HTTPError) and error.code not in (429, 500, 502, 503, 504):
                raise
            failures += 1
            if failures >= 4:
                raise
            time.sleep(2 ** failures)
            continue
        failures = 0
        print(f"Downloaded {last + 1:,} of {expected_size:,} bytes", flush=True)


def extract(archive, part, metadata):
    with zipfile.ZipFile(archive) as zipped:
        if zipped.namelist() != [MEMBER]:
            raise ValueError("Unexpected Kaggle archive members")
        member = zipped.getinfo(MEMBER)
        if metadata.exists():
            if metadata.stat().st_size != member.file_size:
                raise ValueError("Existing metadata size does not match the archive")
            # The prior publication runs to ZIP CRC verification before renaming this file.
            return member.file_size
        with zipped.open(member) as source, part.open("wb") as target:
            shutil.copyfileobj(source, target, BLOCK)
        if part.stat().st_size != member.file_size:
            raise ValueError("Extracted file has the wrong byte length")
        part.chmod(0o444)
        part.rename(metadata)
        return member.file_size


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version", type=int)
    parser.add_argument("--expected-sha256", help="Verify against an established archive SHA-256")
    args = parser.parse_args()
    if args.version < 1:
        parser.error("version must be positive")
    root = data_root()
    name = f"kaggle-arxiv-v{args.version}"
    url = f"{DOWNLOAD}?datasetVersionNumber={args.version}"
    archive = root / "arxiv/raw" / f"{name}.zip"
    metadata = root / "arxiv/metadata" / f"{name}.jsonl"
    receipt = root / "manifests" / f"{name}.json"
    for folder in (archive.parent, metadata.parent):
        folder.mkdir(parents=True, exist_ok=True)
    receipt.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    with archive.with_suffix(".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        previous = json.loads(receipt.read_text()) if receipt.exists() else {}
        if metadata.exists() and not previous and not archive.exists():
            raise ValueError("Unidentified existing metadata; use a separate data root")
        partial_archive = archive.with_suffix(".zip.part")
        download_needed = not archive.exists()
        if download_needed:
            if partial_archive.exists() and zipfile.is_zipfile(partial_archive):
                print("Valid ZIP directory present in partial file; checking archive", flush=True)
            else:
                download(url, partial_archive)
        source = partial_archive if download_needed else archive
        checksum = digest(source)
        known_digest = args.expected_sha256 or previous.get("archive_sha256")
        if known_digest and checksum.lower() != known_digest.lower():
            raise ValueError("Archive SHA-256 mismatch")
        if metadata.exists() and previous:
            if digest(metadata) != previous.get("metadata_sha256"):
                raise ValueError("Existing metadata SHA-256 mismatch")
        elif metadata.exists():
            # Recovery after interruption between publishing metadata and writing its receipt.
            with zipfile.ZipFile(source) as zipped, zipped.open(MEMBER) as stream:
                if hashlib.file_digest(stream, "sha256").hexdigest() != digest(metadata):
                    raise ValueError("Unidentified metadata does not match the archive")
        with tempfile.TemporaryDirectory(dir=metadata.parent) as stage:
            size = extract(source, Path(stage) / MEMBER, metadata)
        if download_needed:
            partial_archive.chmod(0o444)
            partial_archive.rename(archive)
        record = {
            "dataset": DATASET,
            "version_page": f"{DATASET}/versions/{args.version}",
            "download_url": url,
            "dataset_version": args.version,
            "retrieved_at_utc": previous.get("retrieved_at_utc") or (
                datetime.now(UTC).isoformat() if download_needed else None
            ),
            "archive_path": archive.relative_to(root).as_posix(),
            "archive_bytes": archive.stat().st_size,
            "archive_sha256": checksum,
            "metadata_member": MEMBER,
            "metadata_path": metadata.relative_to(root).as_posix(),
            "metadata_bytes": size,
            "metadata_sha256": digest(metadata),
            "metadata_license": "CC0-1.0",
        }
        write_json(receipt, record)
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
