from pathlib import Path
from typing import Optional

import pandas as pd

from analysis_common import build_parser, default_data_roots, print_not_found, print_section, resolve_path


def _preview_excel(excel_path: Path, label: str) -> None:
    try:
        frame = pd.read_excel(excel_path)
        print(f"\n成功读取 {label}: {excel_path}")
        print(frame.head())
    except Exception as exc:
        print(f"读取 {label} 失败: {exc}")


def analyze_core_features(data_root: Optional[str] = None) -> None:
    print_section("核心特征交集分析")
    script_dir = Path(__file__).resolve().parent
    roots = default_data_roots(script_dir)

    features_path = resolve_path(
        target_name="4个模型特征交集.xlsx",
        prefer_file=True,
        explicit_data_root=data_root,
        default_roots=roots,
    )
    if features_path is None:
        print_not_found("4个模型特征交集.xlsx")
    else:
        _preview_excel(features_path, "4个模型特征交集.xlsx")

    intersection_path = resolve_path(
        target_name="交集情况.xlsx",
        prefer_file=True,
        explicit_data_root=data_root,
        default_roots=roots,
    )
    if intersection_path is None:
        print_not_found("交集情况.xlsx")
    else:
        _preview_excel(intersection_path, "交集情况.xlsx")

    print("\n可视化与汇报文件提示：")
    print("- UpSet图.pdf / .tiff（特征交集可视化）")
    print("- core features.pptx（核心特征汇报）")


if __name__ == "__main__":
    parser = build_parser("核心特征交集分析脚本")
    args = parser.parse_args()
    analyze_core_features(data_root=args.data_root)
