import bpy

class VIEW3D_PT_transform_report(bpy.types.Panel):
    bl_idname = "OBJECT_PT_transform_report"
    bl_label = "Transform Report Tool"  #Name des Unterpunkts
    bl_category = "object distance measuring"    #Name des ganzen Panels
    bl_space_type ="VIEW_3D"
    bl_region_type ="UI"

    @classmethod
    def poll(cls, context):
        return (context.active_object is not None)

    def draw_header(self, context):
        layout = self.layout
        layout.label(text=  "Addon von Adrian Kilian",icon="HAND")

    def draw(self,context):
        layout = self.layout
        scene = context.scene
        #copy target
        row = layout.row()
        row.label()
        row = layout.split()
        row.label(text="Duplicate Result, then:")
        row = layout.row()
        row.operator("object.gold_standard", text="Setup Gold Standard Object")
        row.operator("object.post_op", text="Setup Post-OP Object")

        row = layout.row()
        row.operator("object.rename_copy", text="Setup active object for measurement")
        row = layout.row()
        row.label(text="ICP Match Copy to Standard; goto Object Alignment Tab")
        row = layout.row()        
        row.operator("object.reset_locrot", text="Reset Location and Transform")
        row = layout.row()
        row.label(text="Now align copy object back to original")
        row = layout.row()        
        row.operator("object.csv_reportgen",text="CSV Export results -> \-filename.csv-")