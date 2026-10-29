from pxr import Usd, UsdGeom

stage = Usd.Stage.CreateNew("smoke.usda")
UsdGeom.SetStageMetersPerUnit(stage, 1.0)
UsdGeom.Xform.Define(stage, "/World")
cube = UsdGeom.Cube.Define(stage, "/World/REF_1m")
cube.GetSizeAttr().Set(1.0)
stage.GetRootLayer().Save()

s2 = Usd.Stage.Open("smoke.usda")
print("metersPerUnit:", UsdGeom.GetStageMetersPerUnit(s2))   # 必须 1.0
print("upAxis:", UsdGeom.GetStageUpAxis(s2))
for p in s2.Traverse():
    print(p.GetPath(), "|", p.GetTypeName())