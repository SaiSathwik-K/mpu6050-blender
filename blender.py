import bpy

name = "MyLine"
points = [[1, 2, 3], [5, 7, 8], [9, 10, 21]]

# Reuse existing curve data-block or create a new one
curve = bpy.data.curves.get(name)
if curve is None:
    curve = bpy.data.curves.new(name, type='CURVE')
else:
    curve.splines.clear()

curve.dimensions = '3D'
curve.bevel_depth = 0.05
curve.bevel_resolution = 4

spline = curve.splines.new('POLY')
spline.points.add(len(points) - 1)
for point, (x, y, z) in zip(spline.points, points):
    point.co = (x, y, z, 1)

# Reuse existing object or create and link a new one
obj = bpy.data.objects.get(name)
if obj is None:
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
else:
    obj.data = curve
