import bpy
import csv
import os
import logging

logger = logging.getLogger(__name__)
"""
# somewhere in the add-on code

import messagebox

msg = 'Message Text'
bpy.ops.message.messagebox('INVOKE_DEFAULT', message = msg)
"""

"""
class DialogOperator(bpy.types.Operator):
    bl_idname = "object.dialog_operator"
    bl_label = "Simple Dialog Operator"

    my_float: bpy.props.FloatProperty(name="Some Floating Point")
    my_bool: bpy.props.BoolProperty(name="Toggle Option")
    my_string: bpy.props.StringProperty(name="String Value")

    def execute(self, context):
        message = (
            "Popup Values: %f, %d, '%s'" %
            (self.my_float, self.my_bool, self.my_string)
        )
        self.report({'INFO'}, message)
        return {'FINISHED'}

    def invoke(self, context, event):
        wm = context.window_manager
        return wm.invoke_props_dialog(self)


bpy.utils.register_class(DialogOperator)

# Test call.
bpy.ops.object.dialog_operator('INVOKE_DEFAULT')

"""

class OBJECT_OT_csv_reportgen(bpy.types.Operator):
    bl_idname = "object.csv_reportgen"
    bl_label = "Export Measurement Results"
    bl_description = "Export location and rotation data to CSV files and save a screenshot"
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        return context.active_object is not None

    def execute(self, context):
        try:
            # Check if file is saved
            if not bpy.data.is_saved:
                self.report({'WARNING'}, "File not saved. Please save the .blend file first.")
                return {'CANCELLED'}

            active_obj = context.active_object

            # Save measured data using a keyframe
            try:
                bpy.ops.anim.keyframe_insert_menu(type='BUILTIN_KSI_LocRot')
                logger.info(f"Inserted keyframe for {active_obj.name}")
            except Exception as e:
                logger.warning(f"Could not insert keyframe: {e}")

            # Collect Quaternion rotation data
            quat = active_obj.rotation_quaternion
            quatlist = [round(angle, 5) for angle in quat]
            logger.debug(f"Quaternion: {quatlist}")

            # Convert Quaternion to Euler angles
            euler = quat.to_euler('XYZ')
            eulerlist = [round(angle, 5) for angle in euler]
            logger.debug(f"Euler angles: {eulerlist}")

            # Collect location data
            location = active_obj.location
            locatlist = [round(loc, 5) for loc in location]
            logger.debug(f"Location: {locatlist}")

            # Prepare headers
            eul_headerlist = ["X Axis", "Y Axis", "Z Axis"]
            quat_headerlist = ["W Axis", "X Axis", "Y Axis", "Z Axis"]

            # Set CSV output directory
            csv_dir = bpy.path.abspath("//Tabellenauswertung/")
            try:
                if not os.path.isdir(csv_dir):
                    os.makedirs(csv_dir)
                    logger.info(f"Created directory: {csv_dir}")
            except Exception as e:
                error_msg = f"Failed to create output directory: {e}"
                self.report({'ERROR'}, error_msg)
                logger.error(error_msg)
                return {'CANCELLED'}

            # Generate CSV files
            object_name = active_obj.name
            csvpath = os.path.join(csv_dir, object_name)

            try:
                # Write transform (location) CSV
                with open(f"{csvpath}_transform.csv", "w", newline='') as fp:
                    wr = csv.writer(fp, dialect='excel', delimiter=';')
                    wr.writerow(eul_headerlist)
                    wr.writerow(locatlist)
                logger.info(f"Created {csvpath}_transform.csv")

                # Write Euler rotation CSV
                with open(f"{csvpath}_euler_rotation.csv", "w", newline='') as fp:
                    wr = csv.writer(fp, dialect='excel', delimiter=';')
                    wr.writerow(eul_headerlist)
                    wr.writerow(eulerlist)
                logger.info(f"Created {csvpath}_euler_rotation.csv")

                # Write Quaternion rotation CSV
                with open(f"{csvpath}_quaternion_rotation.csv", "w", newline='') as fp:
                    wr = csv.writer(fp, dialect='excel', delimiter=';')
                    wr.writerow(quat_headerlist)
                    wr.writerow(quatlist)
                logger.info(f"Created {csvpath}_quaternion_rotation.csv")

                self.report({'INFO'}, f"CSV files exported for {object_name}")

            except Exception as e:
                error_msg = f"Failed to write CSV files: {e}"
                self.report({'ERROR'}, error_msg)
                logger.error(error_msg)
                return {'CANCELLED'}

            # Save screenshot
            screenshot_dir = bpy.path.abspath("//screenshots/")
            try:
                if not os.path.isdir(screenshot_dir):
                    os.makedirs(screenshot_dir)
                screenpath = os.path.join(screenshot_dir, f"{object_name}.png")
                bpy.ops.screen.screenshot(filepath=screenpath, check_existing=True)
                logger.info(f"Screenshot saved: {screenpath}")
                self.report({'INFO'}, f"Screenshot saved: {object_name}.png")
            except Exception as e:
                logger.warning(f"Could not save screenshot: {e}")
                self.report({'WARNING'}, "Screenshot could not be saved")

            return {'FINISHED'}

        except Exception as e:
            error_msg = f"Export failed: {e}"
            self.report({'ERROR'}, error_msg)
            logger.error(error_msg)
            return {'CANCELLED'}

class OBJECT_OT_csv_gen_all_reports(bpy.types.Operator):
    bl_idname = "object.csv_all_reports"
    bl_label = "Minimal Operator"
    bl_description = "Generate the CSV Output File to save the Rotation and Transform Data for every object in collection."


    def execute(self,context):
        for object in bpy.context.collection.all_objects:
                #save measured data using a keyframe.
            bpy.ops.anim.keyframe_insert_menu(type='BUILTIN_KSI_LocRot')
            
            #GATHER BLENDER DATA IN LISTS

            #collect Quaternion in Quaternion value list
            quat = object.rotation_quaternion
            quatlist = []
            for angle in quat:
                quatlist.append(round(angle,5))
            print("quatlist: "+ str(quatlist))

            #convert Quat into Euler and store Euler values in list
            euler = quat.to_euler('XYZ')
            eulerlist = []
            for angle in euler:
                eulerlist.append(round(angle,5))
            print("eulerlist: "+str(eulerlist))

            #collect location data in location value list
            location = object.location
            locatlist = []
            for loc in location:
                locatlist.append(round(loc,5))
            print("locationlist: "+str(locatlist))
            
            nametemp = object.name
            eul_headerlist = ["X Axis","Y Axis","Z Axis"]
            quat_headerlist = ["W Axis","X Axis","Y Axis","Z Axis"]

            #Set CSV PATH
            if not os.path.isdir(bpy.path.abspath("//Tabellenauswertung/")):
                os.mkdir(bpy.path.abspath("//Tabellenauswertung/"))
            nametemp = object.name
            csvpath =bpy.path.abspath("//Tabellenauswertung/"+str(nametemp))
            #generate CSV
            with open(csvpath+"_transform.csv", "w", newline='') as fp:
                wr = csv.writer(fp, dialect='excel',delimiter=';')
                #Location output
                wr.writerow(eul_headerlist)
                wr.writerow(locatlist)
                fp.close()

            with open(csvpath+"_euler_rotation.csv", "w", newline='') as fp:
                wr = csv.writer(fp, dialect='excel',delimiter=';')
                #Location output
                wr.writerow(eul_headerlist)
                wr.writerow(eulerlist)
                fp.close()

            with open(csvpath+"_quaternion_rotation.csv", "w", newline='') as fp:
                wr = csv.writer(fp, dialect='excel',delimiter=';')
                #Location output
                wr.writerow(quat_headerlist)
                wr.writerow(quatlist)
                fp.close()
                
            print("Created CSV  Files")
            return {'FINISHED'}

