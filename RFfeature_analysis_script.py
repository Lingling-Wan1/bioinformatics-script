from pathlib import Path
from typing import Optional

from analysis_common import build_parser, default_data_roots, print_not_found, print_section, resolve_path


def analyze_shap_plots(data_root: Optional[str] = None) -> None:
    print_section("随机森林(RF) TOP-16特征 SHAP分析")
    script_dir = Path(__file__).resolve().parent
    shap_dir = resolve_path(
        target_name="TOP16shap_plots_tif",
        prefer_file=False,
        explicit_data_root=data_root,
        default_roots=default_data_roots(script_dir),
    )

    if shap_dir is None:
        print_not_found("TOP16shap_plots_tif")
        return

    print(f"找到 SHAP 图目录: {shap_dir}")
    tif_files = sorted(list(shap_dir.glob("*.tif")) + list(shap_dir.glob("*.tiff")))
    print(f"共发现 {len(tif_files)} 张 SHAP 图。")

    if tif_files:
        print("部分文件列表：")
        for path in tif_files[:5]:
            print(f" - {path.name}")
        if len(tif_files) > 5:
            print(" - ...")

    print("\nSHAP 图说明：")
    print("1. Summary Plot：展示 TOP16 特征重要性和影响方向。")
    print("2. Dependence/Waterfall：查看单特征或单样本的边际贡献。")


if __name__ == "__main__":
    parser = build_parser("随机森林 SHAP 分析脚本")
    args = parser.parse_args()
    analyze_shap_plots(data_root=args.data_root)
