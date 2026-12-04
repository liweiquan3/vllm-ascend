"""Small helper for normalising repository names."""


def normalize_repo_name(name: str) -> str:
    """Return ``owner/repo`` in lower case without a trailing ``.git`` suffix.

    Raises:
        ValueError: If ``name`` does not look like ``owner/repo``.
    """
    name = name.strip().removesuffix(".git").lower()
    owner, _, repo = name.partition("/")
    if not owner or not repo or "/" in repo:
        raise ValueError(f"expected 'owner/repo', got {name!r}")
    return f"{owner}/{repo}"
