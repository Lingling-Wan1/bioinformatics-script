# PRAD 结果分析工具集

该目录提供一组面向建模结果复核的分析脚本，覆盖模型指标查看、核心特征交集检查、最佳特征组合汇总，以及 RF 的 SHAP 图结果梳理。  
脚本本身不训练模型，主要用于读取既有结果文件并输出结构化分析信息。

## 目录内脚本职责

### `model_script.py`
- 输入：`模型评估结果_.xlsx`
- 作用：展示模型评估表的基础结构与前几行记录
- 配套图件：`Individual_ROC.pdf/.tiff`、`Metrics_Comparison.pdf/.tiff`

### `feature analysis_script.py`
- 输入：`4个模型特征交集.xlsx`、`交集情况.xlsx`
- 作用：查看多模型特征交集与交叉统计
- 配套材料：`UpSet图.pdf/.tiff`、`core features.pptx`

### `topfeature_analysis_script.py`
- 输入：`Best_Models_Summary.xlsx`
- 作用：检查不同特征数量下的候选最优模型，并列出关联子目录信息
- 配套图件：`Metrics_Legend.tiff`

### `RFfeature_analysis_script.py`
- 输入目录：`TOP16shap_plots_tif`
- 作用：统计 RF TOP 特征相关 SHAP 图像文件并给出快速预览

## 运行前准备

1. 安装依赖

```bash
pip install -r requirements.txt
```

2. 将分析所需 Excel/图像文件放在当前目录（`PRAD_shengmx`）

可使用仓库内复制脚本：

```bash
python copy_to_prad_shengmx.py
```

## 使用方式

在 `PRAD_shengmx` 目录执行：

```bash
python model_script.py
python "feature analysis_script.py"
python topfeature_analysis_script.py
python RFfeature_analysis_script.py
```

如需手动指定数据目录，可附加参数：

```bash
python model_script.py --data-root "你的数据目录"
```

## 说明

- 默认仅在脚本所在目录读取数据（不做外部目录自动回退）。
- 文件名包含空格的脚本（如 `feature analysis_script.py`）请使用引号执行。
