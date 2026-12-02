# 术语表

格式：`English | 一句话解释 | Blender 里对应什么`
每天记 5 个，遇到不懂的随时补。

## 拓扑

| English | 解释 | 对应 |
|---|---|---|
| Mesh | 网格，物体的表面数据 | 物体数据（绿色三角形图标） |
| Topology | 拓扑，面与边怎么排列 | 网格结构本身 |
| Quad | 四边面 | 建模首选面型 |
| Triangle / Tri | 三角面 | 引擎最终只认三角面 |
| N-gon | 五边及以上的面 | 必须清零 |
| Non-manifold | 非流形：开口边、三面共边等不合法拓扑 | QC 的 `open_edges` |
| Normal | 法线，面的朝向 | 蓝色短线朝外 |
| Flip | 法线翻转 | QC 的 `FLIP` 列 |
| Overlap Face | 重叠面 | 两个面完全重合，引擎会闪烁 |

## UV

| English | 解释 | 对应 |
|---|---|---|
| UV | 贴图坐标 | UV 编辑器 |
| Seam | 缝合边，UV 从哪里切开 | `Ctrl+E → 标记缝合边` |
| Island | UV 岛，摊平后的一块 | UV 编辑器里的色块 |
| Unwrap | 展开，把 3D 摊平成 2D | `U → 展开` |
| Pack Islands | 拼排孤岛，把岛排进 0–1 | `UV → 拼排孤岛` |
| Average Island Scale | 孤岛比例平均化，统一纹理密度 | `UV → 孤岛比例平均化` |
| Texel Density | 纹理密度，每米多少像素 | 决定贴图精细度 |
| Overlap (UV) | UV 重叠 | `选择 → 全选重叠` |

## 材质

| English | 解释 | 对应 |
|---|---|---|
| PBR | 基于物理的渲染 | Principled BSDF |
| Base Color / Albedo | 基础色 | Base Color |
| Roughness | 粗糙度，0 镜面 1 磨砂 | Roughness |
| Metallic | 金属度，0 非金属 1 金属 | Metallic |
| Normal Map | 法线贴图 | 蓝紫色贴图 |
| ORM | Occlusion/Roughness/Metallic 打包图 | 引擎常用三合一 |
| Baking | 烘焙，把高模细节烤到贴图 | Cycles 烘焙 |

## 建模

| English | 解释 | 对应 |
|---|---|---|
| Bevel | 倒角 | `Ctrl+B` / 倒角修改器 |
| Support Loop | 支撑环边，控制倒角/细分的硬度 | 手动加一圈边 |
| Subdivision Surface | 细分曲面 | 修改器 |
| Retopology | 重拓扑 | 手工或 Quad Remesh |
| Boolean | 布尔运算 | 修改器 |
| Decimate | 精简，减面 | 修改器 |
| Inset | 内插面 | `I` |
| Extrude | 挤出 | `E` |

## 变换与层级

| English | 解释 | 对应 |
|---|---|---|
| Origin | 原点，物体的定位点 | 橙色小圆点 |
| Apply Transform | 应用变换，把缩放/旋转烘进网格 | `Ctrl+A` |
| Hierarchy | 层级 | 大纲视图 |
| Parent | 父级 | `Ctrl+P` |

## 仿真资产

| English | 解释 | 对应 |
|---|---|---|
| Collision Mesh | 碰撞网格，物理引擎用的简化体 | `UCX_` 前缀 |
| Convex Hull | 凸包/凸壳 | `网格 → 凸包` |
| Articulated | 铰接的，有可动关节 | 抽屉、门、盖子 |
| Joint Limit | 关节限位，转动角度范围 | 铰链角度约束 |
| LOD | 细节层级，远近距离换不同面数 | 引擎里配置 |

## USD

| English | 解释 | 对应 |
|---|---|---|
| USD | Universal Scene Description，通用场景描述格式 | `.usdc` 文件 |
| Prim | USD 里的一个节点 | `/root/Toolbox_Root` |
| Stage | USD 场景（一整个文件） | `Usd.Stage.Open()` |
| Xform | 变换节点，承载位置/旋转/缩放 | 物体层级节点 |
| metersPerUnit | 场景单位，1 表示 1 单位 = 1 米 | 必须 `1.0` |
| upAxis | 上方向轴 | 期望 `Z` |
| Manifest | 资产卡，记录资产的元数据 | `*_manifest.json` |