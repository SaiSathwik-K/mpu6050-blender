import bpy
import serial

PORT = "/dev/cu.usbmodem101"  # e.g. "/dev/ttyUSB0" on Linux

class LivePen(bpy.types.Operator):
    bl_idname = "wm.live_pen"
    bl_label = "Live MPU6050 Pen"

    def execute(self, context):
        self.ser = serial.Serial(PORT, 115200, timeout=0)
        self.buffer = b""
        self.x = self.y = 0.0

        curve = bpy.data.curves.new("LivePen", type='CURVE')
        curve.dimensions = '3D'
        curve.bevel_depth = 0.05
        self.spline = curve.splines.new('POLY')
        self.spline.points[0].co = (0, 0, 0, 1)
        context.collection.objects.link(bpy.data.objects.new("LivePen", curve))

        wm = context.window_manager
        self.timer = wm.event_timer_add(0.03, window=context.window)
        wm.modal_handler_add(self)
        return {'RUNNING_MODAL'}

    def modal(self, context, event):
        if event.type == 'ESC':
            context.window_manager.event_timer_remove(self.timer)
            self.ser.close()
            return {'FINISHED'}

        if event.type == 'TIMER':
            self.buffer += self.ser.read(self.ser.in_waiting)
            *lines, self.buffer = self.buffer.split(b"\n")
            for line in lines:
                try:
                    dt, gx, gy, gz = map(float, line.split(b","))
                except ValueError:
                    continue
                if abs(gy) < 0.05 and abs(gz) < 0.05:
                    continue  # sensor is still
                self.x -= gz * dt * 5
                self.y -= gy * dt * 5
                self.spline.points.add(1)
                self.spline.points[-1].co = (self.x, self.y, 0, 1)

        return {'PASS_THROUGH'}

bpy.utils.register_class(LivePen)
bpy.ops.wm.live_pen()