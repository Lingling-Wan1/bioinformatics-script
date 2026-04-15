from pathlib import Path
from typing import Iterable, List, Optional
import argparse


def default_data_roots(script_dir: Path) -> List[Path]:
    return [script_dir]


def build_parser(description: str) -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument(
        "--data-root",
        default=None,
        help="数据根目录。默认使用脚本所在目录。",
    )
    return parser


def collect_candidates(base_dir: Path, target_name: str) -> List[Path]:
    candidates = []
    direct = base_dir / target_name
    if direct.exists():
        candidates.append(direct)
    for path in base_dir.rglob(target_name):
        if path.name.startswith(".~") or path.name.startswith("~$"):
            continue
        candidates.append(path)
    # 去重并稳定排序
    unique = {path.resolve(): path for path in candidates}
    return sorted(unique.values(), key=lambda p: (len(str(p)), str(p)))


def resolve_path(
    target_name: str,
    prefer_file: bool = True,
    explicit_data_root: Optional[str] = None,
    default_roots: Optional[Iterable[Path]] = None,
) -> Optional[Path]:
    search_roots = []
    if explicit_data_root:
        search_roots.append(Path(explicit_data_root).expanduser().resolve())
    if default_roots:
        search_roots.extend(default_roots)

    for root in search_roots:
        if not root.exists():
            continue
        for candidate in collect_candidates(root, target_name):
            if prefer_file and candidate.is_file():
                return candidate
            if not prefer_file and candidate.is_dir():
                return candidate
    return None


def print_section(title: str) -> None:
    print(f"\n{'=' * 8} {title} {'=' * 8}")


def print_not_found(target: str) -> None:
    print(f"[未找到] {target}")
