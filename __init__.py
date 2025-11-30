# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful, but
# WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTIBILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU
# General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <http://www.gnu.org/licenses/>.

bl_info = {
    "name" : "Transform Report Addon",
    "author" : "Adrian Kilian",
    "description" : "Measure an Objects Transform compared to previous state.",
    "blender" : (2,90, 1),
    "version" : (0, 0, 4),
    "location" : "View3D",
    "warning" : "",
    "category" : "Object"
}

import bpy
from . rename_copy import OBJECT_OT_rename_copy,OBJECT_OT_rename_post_op,OBJECT_OT_rename_gold_standard,OBJECT_OT_lock_parameters
from . ui_panel import VIEW3D_PT_transform_report_pre,VIEW3D_PT_transform_report_setup, VIEW3D_PT_transform_report_measure
from . reset_locrot import OBJECT_OT_reset_locrot
from . measure_empties import OBJECT_OT_add_measure_empty
from . csv_reportgen import OBJECT_OT_csv_reportgen,OBJECT_OT_csv_gen_all_reports
from . preferences import ADDON_Transform_report_preferences

classes = (ADDON_Transform_report_preferences, OBJECT_OT_rename_copy, OBJECT_OT_reset_locrot,OBJECT_OT_add_measure_empty,OBJECT_OT_csv_reportgen,OBJECT_OT_csv_gen_all_reports,OBJECT_OT_rename_post_op,OBJECT_OT_rename_gold_standard,VIEW3D_PT_transform_report_pre,OBJECT_OT_lock_parameters,
VIEW3D_PT_transform_report_setup,VIEW3D_PT_transform_report_measure)


register, unregister = bpy.utils.register_classes_factory(classes)
