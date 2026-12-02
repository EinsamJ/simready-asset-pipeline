# SimReady Asset Pipeline

Blender + bpy + USD 工具集：把 3D 资产按「仿真就绪（sim-ready）」规范批量质检、导出为 USD 并做基础校验。

面向机器人仿真 / 数字孪生方向，重点不是"好看"，而是**结构正确**：真实尺寸、部件层级、UV 规范、独立碰撞体、铰接关节、USD 单位与轴向。

## 脚本

| 脚本 | 作用 | 状态 |
|---|---|---|
| `scripts/asset_qc.py` | 场景内批量质检：三角面 / 非流形边 / n-gon / 法线翻转 / UV 越界 / 未应用变换 | WIP |
| `scripts/usd_smoke_test.py` | 验证 usd-core 环境，检查 metersPerUnit 与 upAxis | done |
| `scripts/asset_export.py` | 应用变换 → 改名 → 生成碰撞 → 导出 USD → 写 manifest | TODO |
| `scripts/usd_validate.py` | 读取 .usdc，校验单位、轴向、层级、包围盒 | TODO |

## 环境

- Blender 5.2 LTS
- Python 3.13.15 + usd-core 26.11

## 规范

见 [docs/conventions.md](docs/conventions.md)

## 资产

| 资产 | 类型 | 渲染面数 | 碰撞面数 | 文件 |
|---|---|---|---|---|
| Tree_Landscape_01 | 植被 | 21,640 | 40 | [manifest](reports/luoboshu_manifest.json) |
| Toolbox_Industrial_01 | 工具道具 | 3,964 | 12 | [manifest](reports/toolbox_manifest.json) |