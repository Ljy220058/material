# Local Environment Status

日期：2026-05-12  
环境：`C:\Users\26318\anaconda3\envs\torch2.5.1`

## 1. 已安装并验证的包

| 包 | 状态 | 版本/说明 |
|---|---|---|
| `torch` | ok | `2.6.0+cu124` |
| `chgnet` | ok | `0.4.2` |
| `pymatgen` | ok | pip package `2026.5.4`，导入版本属性显示 unknown |
| `ase` | ok | `3.28.0` |

## 2. CHGNet smoke test

已运行最小 MgO rocksalt 结构预测：

```text
CHGNet v0.3.0 initialized with 412,525 parameters
CHGNet will run on cuda
chgnet_smoke_ok
dict_keys(['m', 'f', 's', 'e'])
```

说明：本机可以加载 CHGNet 并进行单结构预测。尚未运行 100 structures benchmark。

## 3. pip check 注意事项

`pip check` 显示当前 conda 环境存在多个非本项目依赖冲突。本次安装直接引入的主要变化是：

- `pymatgen` 依赖安装导致 `plotly` 升级到 `6.7.0`。
- `pyportfolioopt 1.5.6` 要求 `plotly < 6.0.0`，因此金融优化相关包可能受影响。

当前 HEO/CHGNet 流程核心包已通过导入和 smoke test。若后续需要金融相关包，应单独处理环境隔离。
