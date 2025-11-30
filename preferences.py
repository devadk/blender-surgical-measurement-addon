import bpy 

class ADDON_Transform_report_preferences(bpy.types.AddonPreferences):
    '''Tooltip here'''
    bl_idname = __package__# here you define the addons customizable props
    ICP_iterations : bpy.props.IntProperty(default=200, name = "Default number of align iterations.")
    study_name : bpy.props.StringProperty(default='Planung-Post-OP',name="(Prefix for output tables) name of study:")

    point1 : bpy.props.StringProperty(default="orbi",name="Measure Point 1 name : ")
    point2 : bpy.props.StringProperty(default="temp",name="Measure Point 2 name : ")
    point3 : bpy.props.StringProperty(default="joch",name="Measure Point 3 name : ")
    point4 : bpy.props.StringProperty(default="prom",name="Measure Point 4 name : ")
        

    # here you specify how they are drawn
    def draw(self, context):
        layout = self.layout
        layout.label(text='Measurement settings')
        layout.prop(self, "ICP_iterations")
        layout.prop(self, "study_name")
        layout.prop(self, "point1")
        layout.prop(self, "point2")
        layout.prop(self, "point3")
        layout.prop(self, "point4")
        