from pathlib import Path
from typing import Optional

import pandas as pd

from analysis_common import build_parser, default_data_roots, print_not_found, print_section, resolve_path


def _list_model_dirs(base_dir: Path) -> None:
    model_dirs = sorted([d for d in base_dir.iterdir() if d.is_dir()])
    if not model_dirs:
        print("未发现模型结果子目录。")
        return
    print("\n各算法最佳特征组合结果目录：")
    for directory in model_dirs:
        file_count = sum(1 for item in directory.iterdir() if item.is_file())
        print(f" - {directory.name}（文件数: {file_count}）")


def analyze_top_models(data_root: Optional[str] = None) -> None:
    print_section("各模型TOP特征筛选分析")
    script_dir = Path(__file__).resolve().parent
    roots = default_data_roots(script_dir)

    summary_path = resolve_path(
        target_name="Best_Models_Summary.xlsx",
        prefer_file=True,
        explicit_data_root=data_root,
        default_roots=roots,
    )
    if summary_path is None:
        print_not_found("Best_Models_Summary.xlsx")
    else:
        try:
            summary = pd.read_excel(summary_path)
            print(f"成功读取: {summary_path}")
            print("\n不同特征数下的最优模型汇总结果：")
            print(summary.head())
            _list_model_dirs(summary_path.parent)
        except Exception as exc:
            print(f"读取 Best_Models_Summary.xlsx 失败: {exc}")

    print("\n其他图表提示：")
    print("- Metrics_Legend.tiff（评估指标图例）")


if __name__ == "__main__":
    parser = build_parser("最优特征子集筛选分析脚本")
    args = parser.parse_args()
    analyze_top_models(data_root=args.data_root)
