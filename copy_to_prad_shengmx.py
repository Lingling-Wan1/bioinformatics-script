from pathlib import Path
from typing import Optional
import shutil


def find_one(source_root: Path, name: str, expect_dir: bool = False) -> Optional[Path]:
    candidates = []
    for path in source_root.rglob(name):
        if expect_dir and not path.is_dir():
            continue
        if not expect_dir and not path.is_file():
            continue
        if path.name.startswith(".~") or path.name.startswith("~$"):
            continue
        candidates.append(path)
    if not candidates:
        return None
    return sorted(candidates, key=lambda p: len(str(p)))[0]


def copy_file_if_found(source_root: Path, target_root: Path, file_name: str, required: bool = True) -> None:
    src = find_one(source_root, file_name, expect_dir=False)
    if src is None:
        if required:
            print(f"[缺失] {file_name}")
        else:
            print(f"[可选未找到] {file_name}")
        return
    dst = target_root / file_name
    shutil.copy2(src, dst)
    print(f"[已复制] {src} -> {dst}")


def copy_dir_if_found(source_root: Path, target_root: Path, dir_name: str, required: bool = True) -> None:
    src = find_one(source_root, dir_name, expect_dir=True)
    if src is None:
        if required:
            print(f"[缺失目录] {dir_name}")
        else:
            print(f"[可选目录未找到] {dir_name}")
        return
    dst = target_root / dir_name
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst)
    print(f"[已复制目录] {src} -> {dst}")


def main() -> None:
    target_root = Path(__file__).resolve().parent
    workspace_root = target_root.parent
    source_root = workspace_root / "盛明雄原图" / "结果"

    if not source_root.exists():
        raise FileNotFoundError(f"未找到源目录: {source_root}")

    required_files = [
        "模型评估结果_.xlsx",
        "4个模型特征交集.xlsx",
        "交集情况.xlsx",
        "Best_Models_Summary.xlsx",
    ]
    required_dirs = ["TOP16shap_plots_tif"]

    optional_files = [
        "Individual_ROC.pdf",
        "Individual_ROC.tiff",
        "Metrics_Comparison.pdf",
        "Metrics_Comparison.tiff",
        "UpSet图.pdf",
        "UpSet图.tiff",
        "core features.pptx",
        "Metrics_Legend.tiff",
    ]

    print(f"源目录: {source_root}")
    print(f"目标目录: {target_root}")
    print("开始复制...\n")

    for name in required_files:
        copy_file_if_found(source_root, target_root, name, required=True)

    for name in required_dirs:
        copy_dir_if_found(source_root, target_root, name, required=True)

    print("\n复制可选产物...")
    for name in optional_files:
        copy_file_if_found(source_root, target_root, name, required=False)

    print("\n完成。")


if __name__ == "__main__":
    main()
