"""Invoke task root namespace."""

from invoke import Collection  # type: ignore[attr-defined]

from tasks import bash, python

ns = Collection()
ns.add_collection(bash)  # type: ignore[arg-type]
ns.add_collection(python)  # type: ignore[arg-type]
