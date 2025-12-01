import bpy
import logging

logger = logging.getLogger(__name__)


class OBJECT_OT_add_measure_empty(bpy.types.Operator):
    """Add a measurement empty at 3D cursor location for landmark measurement"""
    bl_idname = "object.measure_empty"
    bl_label = "Add Measurement Empty"
    bl_description = "Add an empty object at the 3D cursor for anatomical landmark measurement"
    bl_options = {'REGISTER', 'UNDO'}

    empty_name: bpy.props.StringProperty(
        name="Landmark Name",
        description="Name of the anatomical landmark",
        default="Measurement_Point"
    )

    empty_size: bpy.props.FloatProperty(
        name="Display Size",
        description="Size of the empty display",
        default=2.0,
        min=0.1,
        max=10.0
    )

    empty_type: bpy.props.EnumProperty(
        name="Display Type",
        description="Visual representation of the empty",
        items=[
            ('PLAIN_AXES', "Plain Axes", "Simple axes display"),
            ('ARROWS', "Arrows", "Arrows pointing in axis directions"),
            ('SINGLE_ARROW', "Single Arrow", "Single arrow pointing up"),
            ('CIRCLE', "Circle", "Circle display"),
            ('CUBE', "Cube", "Cube display"),
            ('SPHERE', "Sphere", "Sphere display"),
            ('CONE', "Cone", "Cone display"),
        ],
        default='SPHERE'
    )

    auto_parent: bpy.props.BoolProperty(
        name="Parent to Active",
        description="Automatically parent the new empty to the active object",
        default=True
    )

    @classmethod
    def poll(cls, context):
        return context.mode == 'OBJECT'

    def execute(self, context):
        try:
            # Store cursor location
            cursor_location = context.scene.cursor.location.copy()

            # Create empty at cursor
            bpy.ops.object.empty_add(
                type=self.empty_type,
                radius=self.empty_size,
                location=cursor_location
            )

            # Get the newly created empty
            new_empty = context.active_object

            # Rename the empty
            if bpy.data.is_saved:
                filename = bpy.path.basename(bpy.data.filepath)
                filename = filename[:-6]  # Remove .blend
            else:
                filename = "Unsaved"

            # Check addon preferences for landmark names
            preferences = context.preferences.addons[__package__].preferences

            # Use preference names if available, otherwise use default
            new_empty.name = f"{self.empty_name}_{filename}"

            # Set color (orange for measurement points)
            new_empty.color = (1.0, 0.5, 0.0, 1.0)

            # Parent to active object if requested and valid parent exists
            if self.auto_parent and len(context.selected_objects) > 1:
                # Find a mesh object in selection to parent to
                for obj in context.selected_objects:
                    if obj != new_empty and obj.type == 'MESH':
                        new_empty.parent = obj
                        new_empty.matrix_parent_inverse = obj.matrix_world.inverted()
                        logger.info(f"Parented {new_empty.name} to {obj.name}")
                        break

            self.report({'INFO'}, f"Added measurement empty: {new_empty.name}")
            logger.info(f"Created measurement empty at {cursor_location}")

            return {'FINISHED'}

        except Exception as e:
            error_msg = f"Failed to create measurement empty: {str(e)}"
            self.report({'ERROR'}, error_msg)
            logger.error(error_msg)
            return {'CANCELLED'}

    def invoke(self, context, event):
        # Get preferences for default landmark name
        try:
            preferences = context.preferences.addons[__package__].preferences
            # Use first available landmark name from preferences
            if hasattr(preferences, 'point1') and preferences.point1:
                self.empty_name = preferences.point1
        except:
            pass

        # Show dialog for configuration
        return context.window_manager.invoke_props_dialog(self)

    def draw(self, context):
        layout = self.layout
        layout.prop(self, "empty_name")
        layout.prop(self, "empty_type")
        layout.prop(self, "empty_size")
        layout.prop(self, "auto_parent")
