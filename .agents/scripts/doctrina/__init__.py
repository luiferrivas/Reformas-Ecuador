"""Paquete modular de validación determinista Olimpo (0 tokens LLM)."""

from .common import REPO_ROOT, clear_yaml_cache, get_repo_root, load_yaml_file, set_repo_root
from .config_checks import check_configs, check_doctrina_sync, check_yaml_summary_parity
from .fixers import fix_file_content
from .math_checks import check_financial_math
from .md_checks import (
    check_full_file,
    check_historico_headers,
    check_links_in_file,
    check_staged_diff,
)

__all__ = [
    "REPO_ROOT",
    "check_configs",
    "check_doctrina_sync",
    "check_financial_math",
    "check_full_file",
    "check_historico_headers",
    "check_links_in_file",
    "check_staged_diff",
    "check_yaml_summary_parity",
    "clear_yaml_cache",
    "fix_file_content",
    "get_repo_root",
    "load_yaml_file",
    "set_repo_root",
]
