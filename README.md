# Vertical Curve Calculator

A comprehensive Python application for calculating vertical curves in road design, featuring a modern GUI interface and Excel export functionality.

## Features

- **Full Vertical Curve Calculation**: Complete calculation of vertical curves including:
  - Curve type determination (Crest or Sag)
  - K-value selection from standard design tables
  - Curve length calculation (L = K × a)
  - BVC and EVC locations and elevations
  - Station elevations at configurable intervals
  - Tangent elevations and curve offsets

- **Allowable L Calculation**: Quick calculation of minimum required curve length based on design speed and grade change

- **Manual L Input**: Option to enter curve length manually instead of calculating from K-values

- **Excel Export**: Export calculation results to Excel with:
  - Summary sheet with all calculated parameters
  - Station data sheet with elevations, offsets, and tangent elevations

- **Modern GUI**: User-friendly interface built with tkinter featuring:
  - Input validation
  - Real-time calculations
  - Scrollable results tables
  - Clear summary display

## Requirements

- Python 3.7 or higher
- Required packages (see `requirements.txt`):
  - pandas >= 2.0.0
  - openpyxl >= 3.1.0
  - numpy >= 1.24.0

## Installation

1. Clone or download this repository

2. Install required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Running the Application

```bash
python vertical-curve-cal.py
```

### Input Parameters

1. **Design Speed (V)**: Select from dropdown (20-130 km/h)
2. **VPI Kilometer**: Location of Vertical Point of Intersection
3. **VPI Elevation**: Elevation at VPI in meters
4. **Initial Grade (g1)**: Initial grade in percentage (e.g., 2.0 for 2% upgrade)
5. **Final Grade (g2)**: Final grade in percentage (e.g., -2.0 for 2% downgrade)
6. **Station Interval**: Distance between calculation stations in meters (default: 10m)

### Calculation Modes

- **Full Curve Calculation**: Calculates complete vertical curve with all stations and elevations
- **Calculate Allowable L Only**: Calculates only the minimum required curve length

### Manual L Input

- Check "Enter Curve Length (L) manually [m]" to input your own curve length
- When unchecked, L is automatically calculated from K × a

### Calculations

The application uses standard vertical curve formulas:

- **Curve Length**: L = K × a (where a = |g2 - g1|)
- **Offset Formula**: y = (g2 - g1) × x × (L - x) / (200 × L)
- **Curve Elevation**: H_curve = H_tangent + y
- **Midpoint Offset**: e = (g2 - g1) × L / 800

### Curve Type Determination

- **Crest Curve**: When g2 < g1 (going from higher grade to lower grade)
- **Sag Curve**: When g2 > g1 (going from lower grade to higher grade)

### Excel Export

Click "Export to Excel" to save results:
- Summary sheet with all parameters
- Station data sheet with detailed elevations
- Files are automatically timestamped

## K-Value Tables

The application includes standard K-value tables:
- **Table 5-31**: Sag curves (headlight sight distance)
- **Table 5-32**: Sag curves (comfort criteria)
- **Table 5-33**: Crest curves (stopping sight distance)

## Output

The application displays:
- Curve type (Crest or Sag)
- K-value used
- Curve length (L)
- BVC and EVC locations and elevations
- Midpoint elevation
- Complete station data table with:
  - Station location (km)
  - Distance from BVC (m)
  - Tangent elevation (m)
  - Offset y (m)
  - Curve elevation (m)

## Example

**Input:**
- Design Speed: 60 km/h
- VPI: 100 km
- VPI Elevation: 100 m
- Initial Grade (g1): 2.0%
- Final Grade (g2): -2.0%

**Output:**
- Curve Type: Crest
- K-value: 18
- Curve Length: 72 meters
- BVC: 99.964 km, Elevation: 99.280 m
- EVC: 100.036 km, Elevation: 99.280 m

## File Structure

```
Vertical_curves/
├── vertical-curve-cal.py    # Main application file
├── requirements.txt          # Python dependencies
├── LICENSE                   # MIT License
└── README.md                 # This file
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

Copyright © 2025 - Farbod Roshani

## Notes

- All calculations follow standard highway design practices
- Elevations are in meters
- Distances are in meters (converted to kilometers for display)
- Grades are in percentage
- The application validates all inputs and provides error messages for invalid data

## Support

For issues or questions, please refer to the code comments or standard highway design manuals for vertical curve design.

