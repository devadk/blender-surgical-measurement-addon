# Surgical Measurement Addon for Blender

A Blender addon for measuring surgical outcomes in craniofacial and maxillofacial surgery by comparing 3D scans of pre-operative plans (Gold Standard) against post-operative results.

## Features

- **Import 3D Scans**: Support for STL, PLY, and OBJ file formats
- **Object Setup**: Color-coded workflow (Green = Gold Standard, Red = Post-OP, Blue = Measurement)
- **Landmark Placement**: Add measurement empties at anatomical landmarks
- **Transform Measurement**: Calculate location and rotation differences between states
- **Data Export**: Export results to CSV files (transform, Euler angles, quaternions)
- **Documentation**: Automatic screenshot capture for each measurement
- **Batch Processing**: Process multiple measurements in one session

## Installation

### Requirements
- Blender 4.3.0 or higher

### Install Instructions

1. **Download the addon**:
   - Clone this repository or download as ZIP
   - If you downloaded as ZIP, you can install it directly without extracting

2. **Install in Blender**:
   - Open Blender
   - Go to `Edit > Preferences > Add-ons`
   - Click `Install...` button
   - Navigate to the addon folder or ZIP file
   - Select and click `Install Add-on`

3. **Enable the addon**:
   - Search for "Surgical Measurement" in the Add-ons preferences
   - Check the box next to the addon name to enable it
   - The addon panel will appear in the 3D Viewport sidebar

4. **Configure preferences** (optional):
   - Expand the addon in preferences to configure:
     - ICP alignment iterations (default: 200)
     - Study name prefix
     - Custom landmark names (orbitale, temporal, zygomatic, etc.)

## Usage Workflow

### 1. Save Your Project
**Important**: Save your `.blend` file before starting. The addon uses the filename for organizing outputs.

### 2. Import 3D Scans

Located in: **3D Viewport > Sidebar > Surgical Measurements > Import & Prepare Objects**

1. Click the appropriate import button (STL, PLY, or OBJ)
2. Import your **Gold Standard** (pre-op plan) mesh first
3. Import your **Post-OP** (actual result) mesh second
4. Optional: Import boolean objects for reference regions

### 3. Setup Objects

Select each object and click the setup button:

- **Setup Gold Standard**: Names the object, applies green material, locks transforms
- **Setup Post-OP**: Names the object, applies red material, enables rotation mode
- **Setup Measurement**: Names the object, applies blue material, prepares for measurement

### 4. Alignment

1. **Align Gold Standard** to world axes (manual rotation)
2. **Align Post-OP** to Gold Standard:
   - Use ICP (Iterative Closest Point) or manual alignment
   - Focus on **unchanged anatomical regions** (e.g., skull base)
3. **Lock Post-OP** transforms when alignment is complete

### 5. Measurement Process

Located in: **3D Viewport > Sidebar > Surgical Measurements > Measure Process**

#### Place Landmarks:

1. Select the Gold Standard object
2. Click on the mesh surface where you want to measure
3. Click **Snap Cursor to Selected**
4. Click **Add Measurement Empty** to place a landmark
5. Give it a meaningful name (e.g., "Orbitale_Right")
6. Click **Parent To** and select the Gold Standard object

#### Capture Baseline:

1. Select the measurement empty
2. Click **Reset Location and Rotation**
   - This sets a keyframe at Frame 1 (baseline position)
   - Timeline advances to end frame automatically

#### Measure Displacement:

1. Still at end frame, manually move/rotate the empty to match its position on the Post-OP mesh
2. Click **Export Results** to save measurements

### 6. Export

The addon creates:

**Directory structure**:
```
your_project_folder/
├── your_file.blend
├── Tabellenauswertung/
│   ├── MeasurementName_transform.csv
│   ├── MeasurementName_euler_rotation.csv
│   └── MeasurementName_quaternion_rotation.csv
└── screenshots/
    └── MeasurementName.png
```

**CSV format**:
- **transform.csv**: Location differences (X, Y, Z in Blender units)
- **euler_rotation.csv**: Rotation differences as Euler angles (X, Y, Z in radians)
- **quaternion_rotation.csv**: Rotation differences as quaternions (W, X, Y, Z)
- All values rounded to 5 decimal places
- Semicolon-delimited for Excel compatibility

## Measurement Interpretation

### Location Data
- **X, Y, Z values**: Translation in Blender units (usually millimeters if imported correctly)
- Positive/negative indicates direction of displacement

### Rotation Data
- **Euler angles**: XYZ rotation order, values in radians
  - Convert to degrees: `degrees = radians × (180/π)`
- **Quaternions**: More accurate for 3D rotations, no gimbal lock
  - Format: W (scalar), X, Y, Z (vector components)

## Tips & Best Practices

1. **File Naming**: Use descriptive filenames for your `.blend` files (e.g., `Patient123_Maxilla.blend`)
2. **Scale**: Ensure meshes are imported at correct scale (1 unit = 1 mm recommended)
3. **Alignment**: Use anatomical landmarks in unchanged regions for ICP alignment
4. **Measurement Points**: Choose consistent, reproducible anatomical landmarks
5. **Backup**: Keep original scan files separate from Blender project
6. **Multiple Measurements**: Repeat measurements 2-3 times to assess reliability

## Common Landmarks for Craniofacial Surgery

The addon preferences include default landmark names:
- **orbi**: Orbitale (inferior orbital rim)
- **temp**: Temporal point
- **joch**: Zygomatic point (zygion)
- **prom**: Prominence point

Customize these in addon preferences for your specific procedure.

## Troubleshooting

### "File not saved" warning
- Save your `.blend` file before exporting results

### Objects not visible
- Check object visibility in Outliner
- Adjust viewport shading (try Material Preview or Rendered view)

### Material colors not showing
- Enable "Studio" or "MatCap" lighting in viewport
- Check that object has material slots

### Screenshot not saved
- Ensure you have write permissions in project directory
- Check Blender console for error messages

### Addon not appearing
- Verify Blender version is 4.3.0 or higher
- Check that addon is enabled in Preferences
- Look in the "Surgical Measurements" tab in 3D Viewport sidebar

## Development

### Project Structure
```
blender-surgical-measurement-addon/
├── __init__.py              # Addon registration
├── ui_panel.py              # User interface panels
├── csv_reportgen.py         # CSV export functionality
├── rename_copy.py           # Object setup operators
├── reset_locrot.py          # Reset transform operator
├── measure_empties.py       # Landmark placement operator
├── preferences.py           # Addon preferences
└── result_compiler/         # Batch processing scripts
    ├── compile_transform.py
    ├── compile_euler.py
    └── compile_quaternion.py
```

### Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Test your changes in Blender 4.3+
4. Submit a pull request

### Reporting Issues

Found a bug? Please report it at:
https://github.com/devadk/blender-surgical-measurement-addon/issues

Include:
- Blender version
- Addon version
- Steps to reproduce
- Error messages from Blender console

## License

This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.

## Author

**Adrian Kilian**

## Acknowledgments

Developed for use in craniofacial and maxillofacial surgical research. Special thanks to the surgical teams who provided feedback and validation data.

## Citation

If you use this addon in your research, please cite:

```
Kilian, A. (2025). Surgical Measurement Addon for Blender.
GitHub: https://github.com/devadk/blender-surgical-measurement-addon
```

## Version History

### v1.0.0 (2025) - Blender 4.3+ Update
- Updated for Blender 4.3.0 compatibility
- Added measure_empties.py module for landmark placement
- Improved error handling and logging throughout
- Modernized UI with icons and better descriptions
- Enhanced CSV export with better error messages
- Renamed to "Surgical Measurement Addon"
- Changed panel category to "Surgical Measurements"

### v0.0.4 (2021) - Original Version
- Initial release for Blender 2.90
- Basic measurement workflow
- CSV export functionality
- Screenshot capture
