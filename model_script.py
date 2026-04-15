from pathlib import Path
from typing import Optional

import pandas as pd

from analysis_common import build_parser, default_data_roots, print_not_found, print_section, resolve_path


def analyze_model_comparison(data_root: Optional[str] = None) -> None:
    print_section("模型对比结果分析")
    script_dir = Path(__file__).resolve().parent
    excel_path = resolve_path(
        target_name="模型评估结果_.xlsx",
        prefer_file=True,
        explicit_data_root=data_root,
        default_roots=default_data_roots(script_dir),
    )

    if excel_path is None:
        print_not_found("模型评估结果_.xlsx")
    else:
        try:
            df = pd.read_excel(excel_path)
            print(f"成功读取: {excel_path}")
            print("\n表格基本信息：")
            df.info()
            print("\n模型评估指标前几行数据：")
            print(df.head())
        except Exception as exc:
            print(f"读取 Excel 失败: {exc}")

    print("\n可视化文件提示：")
    print("- Individual_ROC.pdf / .tiff（各模型 ROC 曲线）")
    print("- Metrics_Comparison.pdf / .tiff（多指标对比图）")
    print("建议直接使用 PDF/图像查看器查看。")


if __name__ == "__main__":
    parser = build_parser("模型对比结果分析脚本")
    args = parser.parse_args()
    analyze_model_comparison(data_root=args.data_root)
