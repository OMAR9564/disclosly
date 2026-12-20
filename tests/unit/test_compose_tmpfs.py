"""The api's tmpfs mounts belong to the image's non-root user.

A tmpfs without uid/gid is created world-writable, but `docker restart` (and a host reboot)
remounts it as root 0755: the `app` user can no longer write Prometheus files and every request
fails (found in the Phase 4 restart test, 2026-12-20)."""

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]


def test_api_tmpfs_is_owned_by_the_app_user() -> None:
    dockerfile = (ROOT / "api" / "Dockerfile").read_text(encoding="utf-8")
    uid = re.search(r"useradd [^\n]*--uid (\d+)", dockerfile)
    gid = re.search(r"groupadd [^\n]*--gid (\d+)", dockerfile)
    assert uid and gid
    compose = yaml.safe_load((ROOT / "infra" / "docker-compose.yml").read_text(encoding="utf-8"))
    mounts = compose["services"]["api"]["tmpfs"]
    assert mounts
    for mount in mounts:
        _, _, options = mount.partition(":")
        opts = dict(o.split("=", 1) for o in options.split(",") if "=" in o)
        assert opts.get("uid") == uid.group(1), mount
        assert opts.get("gid") == gid.group(1), mount
