"""Invoke task root namespace."""

from invoke import Collection

from tasks import bash

ns = Collection()
ns.add_collection(bash)
