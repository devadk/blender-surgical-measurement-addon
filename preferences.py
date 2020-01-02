import bpy 

class ADDON_Transform_report_preferences(bpy.types.AddonPreferences):
    '''Tooltip here'''
    bl_idname = __package__# here you define the addons customizable props
    ICP_iterations = bpy.props.IntProperty(default=200)
    study_name = bpy.props.StringProperty(default='Planung-Post-OP',name="(Prefix for output tables) name of study:")


    # here you specify how they are drawn
    def draw(self, context):
        layout = self.layout
        layout.label(text='Measurement settings')
        layout.prop(self, "some_prop")
        layout.prop(self, "study_name")