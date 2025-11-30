import bpy

"""
section import  
    import files / link bool objects
    maybe prep obj button?
align to axis
    rotation tools
prep obj
    ideally custom prop for custom names, default setable in addon preferences
    label buttons, lock downs


ICP align unchanged volumes

icp object labels
icp align button


prep measure obj

duplicate ops
prep measure obj


ICP align measure object to post stage

Reset measure object aligned at post OP

ICP align measure object to gold standard

export CSV

export button
show transforms of active object
"""

class VIEW3D_PT_transform_report():
    bl_space_type = 'VIEW_3D'
    bl_region_type ="UI"
    bl_category = "object distance measuring"    #Name des ganzen Panels
    
    @classmethod
    def poll(cls, context):
        return (context.object is not None)

    def current_active_object(self,context,row):
        if len(context.selected_objects)==1:
            row.label(text="Selected and active object is: " + context.object.name)
        elif len(context.selected_objects)>1:
            row.label(text="Careful! Multiple objects are selected, active is: " + context.active_object.name)
        else:
            row.label(text="none selected, active object is " + context.active_object.name)
class VIEW3D_PT_transform_report_pre(VIEW3D_PT_transform_report, bpy.types.Panel):

    bl_label = "Preprocess File"
    #bl_parent_id = "VIEW3D_PT_transform_report_setup"
    bl_options = {'DEFAULT_CLOSED'}
    
    def draw(self,context):
        layout = self.layout
        
        row = layout.row(align=True)
        row = layout.row(align=True)
        row.operator("wm.save_as_mainfile", text="Save as...")    
          
class VIEW3D_PT_transform_report_setup( VIEW3D_PT_transform_report, bpy.types.Panel):
    # defining the first drop down panel of the addon
    bl_idname = "OBJECT_PT_transform_report_setup"
    bl_label = "Import & Prepare Objects"  #Name des Unterpunkts

    def draw(self,context):
        layout = self.layout
        
        layout.label(text="Addon von Adrian Kilian",icon="HAND")

        row = layout.box()
        row.label(text="Import objects necessary for measurement.")
        # Create two columns, by using a split layout.
        split = layout.split()

        # First column
        col = split.column(align=True)
        col.label(text="1. import Goldstandard file") #TODO  implement custom bools my_bool: bpy.props.BoolProperty(name="Toggle Option")
        col.label(text="2. import Post-OP file")
        col.label(text="3. import bool objects (optional)")

        #Second column
        #add import buttons
        col = split.column(align=True)
        col.operator("import_mesh.stl", text="import .STL")
        col.operator("import_mesh.ply", text="import .PLY")
        col.operator("import_scene.obj", text="import .OBJ")
        
        #setup operators: rename, lock objects that need locking, adjust materials
        row = layout.box()
        row.label(text="Select one at a time and click for setup.")
        row = layout.row(align=True)
        self.current_active_object(context,row)
        row = layout.row(align=True)
        row.operator("object.gold_standard", text="Setup Gold Standard Object")
        row.operator("object.post_op", text="Setup Post-OP Object")
        row.operator("object.rename_copy", text="Setup Measurement Object")
        # rotate to axis and ICP onto eachother!
        row = layout.box()
        row.label(text="Align Gold Standard obj to World Axes.")

        #rotational tools, possibly view tools
        row = layout.box()
        row.label(text="Align Post-OP Object to Gold Standard object in unchanged area.")
        row = layout.row(align=True)
        self.current_active_object(context,row)
        row = layout.row(align=True)
        row.operator("object.lock_parameters", text="Lockdown Post-OP Object")
        
        #ICP align unchanged volume parts
        #icp object labels
        #icp align button
class VIEW3D_PT_transform_report_measure(VIEW3D_PT_transform_report, bpy.types.Panel):

    bl_label = "Measure process"
    #bl_parent_id = "VIEW3D_PT_transform_report"


    def draw(self,context):
        layout = self.layout
        
        layout.use_property_split = True
        layout.use_property_decorate = False  # No animation.
        row = layout.box()
        row.label(text="Add measurement objects, realign and export results.")
        row = layout.row()
        self.current_active_object(context,row)
        row = layout.row(align=True)
        row.operator("view3d.snap_cursor_to_selected", text="Snap Cursor to Selected")
        #row = layout.row(align=True)
        #row.operator("object.measure_empty", text="Add Measurement empty")
        row = layout.row(align=True)
        row.operator("object.parent_set", text="Parent To")
        #row = layout.row()
        #row.label(text="ICP Match Copy to Standard; goto Object Alignment Tab")
        row = layout.box()
        row.label(text="Match Measure Object to Gold-Standard and pick measure point.")
        row = layout.row()        
        row.operator("object.reset_locrot", text="Reset Location and Transform")
        row = layout.row()
        row.label(text="Now align copy object back to original")

        #code from object panel

        layout.use_property_split = True
        flow = layout.grid_flow(row_major=True, columns=0, even_columns=True, even_rows=False, align=False)
        ob = context.object
        col = flow.column()
        row = col.row(align=True)
        row.prop(ob, "location")
        row.prop(ob, "lock_location", text="", emboss=False, icon='DECORATE_UNLOCKED')
        row.use_property_decorate = False
        # display rotation information of object
        rotation_mode = ob.rotation_mode
        if rotation_mode == 'QUATERNION':
            col = flow.column()
            row = col.row(align=True)
            row.prop(ob, "rotation_quaternion", text="Rotation")
            sub = row.column(align=True)
            sub.use_property_decorate = False
            sub.prop(ob, "lock_rotation_w", text="", emboss=False, icon='DECORATE_UNLOCKED')
            sub.prop(ob, "lock_rotation", text="", emboss=False, icon='DECORATE_UNLOCKED')
        elif rotation_mode == 'AXIS_ANGLE':
            col = flow.column()
            row = col.row(align=True)
            row.prop(ob, "rotation_axis_angle", text="Rotation")
            sub = row.column(align=True)
            sub.use_property_decorate = False
            sub.prop(ob, "lock_rotation_w", text="", emboss=False, icon='DECORATE_UNLOCKED')
            sub.prop(ob, "lock_rotation", text="", emboss=False, icon='DECORATE_UNLOCKED')
        else:
            col = flow.column()
            row = col.row(align=True)
            row.prop(ob, "rotation_euler", text="Rotation")
            row.use_property_decorate = False
            row.prop(ob, "lock_rotation", text="", emboss=False, icon='DECORATE_UNLOCKED')

        row = layout.row()
        row.label(text="'Export results' saves active obj LocRot data")
        row = layout.row()
        row.label(text="under -filename.csv and takes a screenshot.")
        row = layout.row()
        
        row.scale_y = 3.0        
        row.operator("object.csv_reportgen",text="Export results")