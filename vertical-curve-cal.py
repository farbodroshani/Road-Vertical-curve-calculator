import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import pandas as pd
import numpy as np
from datetime import datetime

class VerticalCurveCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Vertical Curve Calculator")
        self.root.geometry("900x700")
        self.root.configure(bg='#f0f0f0')
        
        # K-value tables
        self.TABLE_5_31 = {
            20: 1, 30: 2, 40: 4, 50: 7, 60: 11, 70: 17, 80: 26,
            90: 39, 100: 52, 110: 74, 120: 95, 130: 124
        }
        self.TABLE_5_32 = {
            30: 17, 40: 23, 50: 30, 60: 38, 70: 51, 80: 69,
            90: 91, 100: 119, 110: 146, 120: 181, 130: 224
        }
        self.TABLE_5_33 = {
            20: 3, 30: 6, 40: 9, 50: 13, 60: 18, 70: 23, 80: 30,
            90: 38, 100: 45, 110: 55, 120: 63, 130: 73
        }
        
        self.setup_ui()
        
    def setup_ui(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="Vertical Curve Calculator", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Input frame
        input_frame = ttk.LabelFrame(main_frame, text="Input Parameters", padding="10")
        input_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        # Design Speed
        ttk.Label(input_frame, text="Design Speed (V) [km/h]:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.speed_var = tk.StringVar(value="60")
        speed_combo = ttk.Combobox(input_frame, textvariable=self.speed_var, 
                                   values=[20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130],
                                   width=15, state='readonly')
        speed_combo.grid(row=0, column=1, sticky=tk.W, padx=5, pady=5)
        
        # VPI Kilometer
        ttk.Label(input_frame, text="VPI Kilometer [km]:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.vpi_km_var = tk.StringVar(value="100")
        ttk.Entry(input_frame, textvariable=self.vpi_km_var, width=18).grid(row=1, column=1, sticky=tk.W, padx=5, pady=5)
        
        # VPI Elevation
        ttk.Label(input_frame, text="VPI Elevation (H_VPI) [m]:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.vpi_elev_var = tk.StringVar(value="100")
        ttk.Entry(input_frame, textvariable=self.vpi_elev_var, width=18).grid(row=2, column=1, sticky=tk.W, padx=5, pady=5)
        
        # Initial Grade
        ttk.Label(input_frame, text="Initial Grade (g1) [%]:").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.g1_var = tk.StringVar(value="2.0")
        ttk.Entry(input_frame, textvariable=self.g1_var, width=18).grid(row=3, column=1, sticky=tk.W, padx=5, pady=5)
        
        # Final Grade
        ttk.Label(input_frame, text="Final Grade (g2) [%]:").grid(row=4, column=0, sticky=tk.W, pady=5)
        self.g2_var = tk.StringVar(value="-2.0")
        ttk.Entry(input_frame, textvariable=self.g2_var, width=18).grid(row=4, column=1, sticky=tk.W, padx=5, pady=5)
        
        # Station interval
        ttk.Label(input_frame, text="Station Interval [m]:").grid(row=5, column=0, sticky=tk.W, pady=5)
        self.interval_var = tk.StringVar(value="10")
        ttk.Entry(input_frame, textvariable=self.interval_var, width=18).grid(row=5, column=1, sticky=tk.W, padx=5, pady=5)
        
        # L input option
        self.manual_l_var = tk.BooleanVar(value=False)
        l_check = ttk.Checkbutton(input_frame, text="Enter Curve Length (L) manually [m]:", 
                                 variable=self.manual_l_var, command=self.toggle_l_input)
        l_check.grid(row=6, column=0, sticky=tk.W, pady=5)
        
        # L input field (initially disabled)
        self.l_var = tk.StringVar(value="")
        self.l_entry = ttk.Entry(input_frame, textvariable=self.l_var, width=18, state='disabled')
        self.l_entry.grid(row=6, column=1, sticky=tk.W, padx=5, pady=5)
        
        # Calculation mode
        mode_frame = ttk.LabelFrame(input_frame, text="Calculation Mode", padding="5")
        mode_frame.grid(row=8, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        self.calc_mode_var = tk.StringVar(value="full")
        ttk.Radiobutton(mode_frame, text="Full Curve Calculation", variable=self.calc_mode_var, 
                       value="full").pack(side=tk.LEFT, padx=10)
        ttk.Radiobutton(mode_frame, text="Calculate Allowable L Only", variable=self.calc_mode_var, 
                       value="l_only").pack(side=tk.LEFT, padx=10)
        
        # Buttons frame
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=10)
        
        ttk.Button(button_frame, text="Calculate", command=self.calculate).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Export to Excel", command=self.export_to_excel).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Clear", command=self.clear_results).pack(side=tk.LEFT, padx=5)
        
        # Results frame
        results_frame = ttk.LabelFrame(main_frame, text="Results", padding="10")
        results_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        main_frame.rowconfigure(3, weight=1)
        main_frame.columnconfigure(0, weight=1)
        
        # Summary text
        self.summary_text = tk.Text(results_frame, height=8, width=70, wrap=tk.WORD)
        self.summary_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)
        
        # Scrollbar for summary
        summary_scroll = ttk.Scrollbar(results_frame, orient=tk.VERTICAL, command=self.summary_text.yview)
        summary_scroll.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.summary_text.configure(yscrollcommand=summary_scroll.set)
        
        # Table frame for station data
        table_frame = ttk.LabelFrame(main_frame, text="Station Elevations", padding="10")
        table_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        main_frame.rowconfigure(4, weight=1)
        
        # Treeview for table
        columns = ('Station', 'Distance', 'Tangent', 'Offset', 'Elevation')
        self.tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=10)
        self.tree.heading('Station', text='Station (km)')
        self.tree.heading('Distance', text='Distance (m)')
        self.tree.heading('Tangent', text='Tangent Elev. (m)')
        self.tree.heading('Offset', text='Offset y (m)')
        self.tree.heading('Elevation', text='Curve Elev. (m)')
        self.tree.column('Station', width=120)
        self.tree.column('Distance', width=100)
        self.tree.column('Tangent', width=120)
        self.tree.column('Offset', width=100)
        self.tree.column('Elevation', width=120)
        self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        table_frame.columnconfigure(0, weight=1)
        table_frame.rowconfigure(0, weight=1)
        
        # Scrollbar for table
        table_scroll = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        table_scroll.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.tree.configure(yscrollcommand=table_scroll.set)
        
        # Copyright notice
        copyright_label = ttk.Label(main_frame, text="© 2025 - Farbod Roshani", 
                                   font=('Arial', 8), foreground='gray')
        copyright_label.grid(row=5, column=0, columnspan=2, pady=(5, 0))
        
        # Store calculation results
        self.calculation_results = None
        self.station_data = []
    
    def toggle_l_input(self):
        """Enable/disable L input field based on checkbox"""
        if self.manual_l_var.get():
            self.l_entry.config(state='normal')
        else:
            self.l_entry.config(state='disabled')
            self.l_var.set("")
        
    def validate_inputs(self, l_only=False):
        try:
            V = float(self.speed_var.get())
            if V not in [20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130]:
                raise ValueError("Design speed must be one of: 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130")
            
            g1 = float(self.g1_var.get())
            g2 = float(self.g2_var.get())
            
            if l_only:
                return V, g1, g2
            
            km_VPI = float(self.vpi_km_var.get())
            H_VPI = float(self.vpi_elev_var.get())
            interval = float(self.interval_var.get())
            
            if interval <= 0:
                raise ValueError("Station interval must be greater than 0")
            
            # Check if manual L is provided
            manual_l = None
            if self.manual_l_var.get():
                l_value = self.l_var.get().strip()
                if not l_value:
                    raise ValueError("Please enter a value for L when 'Enter L manually' is checked")
                manual_l = float(l_value)
                if manual_l <= 0:
                    raise ValueError("L must be greater than 0")
            
            return V, km_VPI, H_VPI, g1, g2, interval, manual_l
        except ValueError as e:
            messagebox.showerror("Input Error", f"Invalid input: {str(e)}")
            return None
    
    def calculate_allowable_l(self):
        """Calculate only the allowable minimum curve length L"""
        inputs = self.validate_inputs(l_only=True)
        if inputs is None:
            return
        
        V, g1, g2 = inputs
        
        # Calculate absolute change in grade
        a_ = abs(g2 - g1)
        
        # Determine curve type and K value
        # Crest: g2 < g1 (going from higher grade to lower grade, convex upward)
        # Sag: g2 > g1 (going from lower grade to higher grade, concave upward)
        if g2 < g1:
            # Vertical Curve is Crest
            K = self.TABLE_5_33.get(int(V))
            if K is None:
                messagebox.showerror("Error", f"Design speed {V} km/h not in table")
                return
            curve_type = "Crest"
        else:
            # Vertical Curve is Sag
            K_1 = self.TABLE_5_31.get(int(V))
            K_2 = self.TABLE_5_32.get(int(V))
            if K_1 is None or K_2 is None:
                messagebox.showerror("Error", f"Design speed {V} km/h not in table")
                return
            K = max(K_1, K_2)
            curve_type = "Sag"
        
        # Calculate allowable curve length
        L = round(K * a_)
        
        # Store results
        self.calculation_results = {
            'curve_type': curve_type,
            'L': L,
            'K': K,
            'a': a_,
            'V': V,
            'g1': g1,
            'g2': g2,
            'l_only': True
        }
        
        # Display results
        self.display_results()
    
    def calculate(self):
        # Check calculation mode
        if self.calc_mode_var.get() == "l_only":
            self.calculate_allowable_l()
            return
        
        inputs = self.validate_inputs()
        if inputs is None:
            return
        
        V, km_VPI, H_VPI, g1, g2, interval, manual_l = inputs
        
        # Calculate absolute change in grade
        a_ = abs(g2 - g1)
        
        # Determine curve type and K value
        # Crest: g2 < g1 (going from higher grade to lower grade, convex upward)
        # Sag: g2 > g1 (going from lower grade to higher grade, concave upward)
        if g2 < g1:
            # Vertical Curve is Crest
            K = self.TABLE_5_33.get(int(V))
            if K is None:
                messagebox.showerror("Error", f"Design speed {V} km/h not in table")
                return
            curve_type = "Crest"
        else:
            # Vertical Curve is Sag
            K_1 = self.TABLE_5_31.get(int(V))
            K_2 = self.TABLE_5_32.get(int(V))
            if K_1 is None or K_2 is None:
                messagebox.showerror("Error", f"Design speed {V} km/h not in table")
                return
            K = max(K_1, K_2)
            curve_type = "Sag"
        
        # Use manual L if provided, otherwise calculate from K
        if manual_l is not None:
            L = round(manual_l)
            manual_l_used = True
        else:
            L = round(K * a_)
            manual_l_used = False
        
        # Calculate BVC and EVC (L is in meters, convert to km)
        Bvc_km = float(km_VPI) - (L / 2000)  # L/2 in meters converted to km
        Evc_km = float(km_VPI) + (L / 2000)
        
        # Calculate elevations
        H_Bvc = H_VPI - (g1 * (L / 2) / 100)
        H_Evc = H_VPI + (g2 * (L / 2) / 100)
        
        # Calculate midpoint elevation offset (e)
        # e = (g2 - g1) * L / 800, but we use absolute value for a_
        # The actual offset depends on the sign of (g2 - g1)
        e_ = abs(g2 - g1) * L / 800
        
        # Generate station data using the standard vertical curve formula
        # Standard formula: y = (g2 - g1) * x * (L - x) / (200 * L)
        # This ensures y = 0 at BVC (x=0) and y = 0 at EVC (x=L)
        # Can also be written as: y = 4e * (x/L) * (1 - x/L) where e = (g2 - g1) * L / 800
        self.station_data = []
        for i in range(0, L + 1, int(interval)):
            x = i
            # Calculate offset using standard formula that ensures curve meets tangent at both ends
            if L > 0:
                # Standard formula: y = (g2 - g1) * x * (L - x) / (200 * L)
                y = (g2 - g1) * x * (L - x) / (200 * L)
            else:
                y = 0
            
            # Calculate tangent elevation at distance x from BVC
            # Tangent follows the initial grade g1
            H_tangent = H_Bvc + (g1 * x / 100)
            
            # Calculate curve elevation: H_curve = H_tangent + y
            # The sign of y (from g2 - g1) automatically handles the curve type:
            # - If g2 > g1 (Sag): y is positive, curve is above tangent
            # - If g2 < g1 (Crest): y is negative, curve is below tangent
            H_x = H_tangent + y
            
            km_x = Bvc_km + (x / 1000)
            self.station_data.append({
                'Station (km)': round(km_x, 3),
                'Distance from BVC (m)': x,
                'Elevation (m)': round(H_x, 3),
                'Offset (y) (m)': round(y, 4),
                'Tangent Elevation (m)': round(H_tangent, 3)
            })
        
        # Calculate midpoint elevation using the standard formula
        x_mid = L / 2
        if L > 0:
            y_mid = (g2 - g1) * x_mid * (L - x_mid) / (200 * L)
        else:
            y_mid = 0
        H_tangent_mid = H_Bvc + (g1 * x_mid / 100)
        H_mid = H_tangent_mid + y_mid
        
        # Store results
        self.calculation_results = {
            'curve_type': curve_type,
            'L': L,
            'K': K,
            'a': a_,
            'e': e_,
            'Bvc_km': Bvc_km,
            'Evc_km': Evc_km,
            'H_Bvc': H_Bvc,
            'H_Evc': H_Evc,
            'H_mid': H_mid,
            'V': V,
            'km_VPI': km_VPI,
            'H_VPI': H_VPI,
            'g1': g1,
            'g2': g2,
            'l_only': False,
            'manual_l': manual_l_used
        }
        
        # Display results
        self.display_results()
    
    def display_results(self):
        if self.calculation_results is None:
            return
        
        # Clear previous results
        self.summary_text.delete(1.0, tk.END)
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Check if L-only calculation
        if self.calculation_results.get('l_only', False):
            # Display only L calculation results
            summary = f"""Allowable Minimum Curve Length Calculation
{'='*50}
Curve Type: {self.calculation_results['curve_type']}
Design Speed: {self.calculation_results['V']} km/h
K-value: {self.calculation_results['K']}
Grade Change (a): {self.calculation_results['a']:.2f}%

{'='*50}
ALLOWABLE MINIMUM LENGTH (L): {self.calculation_results['L']} meters

Formula: L = K × a
Where:
  L = Minimum required curve length (m)
  K = K-value from design tables
  a = |g2 - g1| = {self.calculation_results['a']:.2f}%

Initial Grade (g1): {self.calculation_results['g1']:.2f}%
Final Grade (g2): {self.calculation_results['g2']:.2f}%
"""
            self.summary_text.insert(1.0, summary)
            # No station data for L-only calculation
            return
        
        # Display full calculation summary
        l_source = " (Manually Entered)" if self.calculation_results.get('manual_l', False) else " (Calculated from K × a)"
        e_value = self.calculation_results.get('e', self.calculation_results.get('a', 0) * self.calculation_results['L'] / 800)
        summary = f"""Vertical Curve Summary
{'='*50}
Curve Type: {self.calculation_results['curve_type']}
Design Speed: {self.calculation_results['V']} km/h
K-value: {self.calculation_results['K']}
Grade Change (a): {self.calculation_results['a']:.2f}%

Length of Vertical Curve (L): {self.calculation_results['L']} meters{l_source}
Midpoint Offset (e): {e_value:.4f} meters

Elevation Formula: y = (g2 - g1) × x × (L - x) / (200 × L)
  This can also be written as: y = 4e × (x/L) × (1 - x/L)
  Where e = (g2 - g1) × L / 800 (midpoint offset)
Curve Elevation: H_curve = H_tangent + y
  - The sign of y is automatically determined by (g2 - g1)
  - Sag curve (g2 > g1): y is positive, curve above initial tangent
  - Crest curve (g2 < g1): y is negative, curve below initial tangent
  - At BVC (x=0) and EVC (x=L): y = 0, curve meets tangent

VPI Location: {self.calculation_results['km_VPI']} km
VPI Elevation: {self.calculation_results['H_VPI']:.3f} m

Beginning of Vertical Curve (BVC):
  Location: {self.calculation_results['Bvc_km']:.3f} km
  Elevation: {self.calculation_results['H_Bvc']:.3f} m

End of Vertical Curve (EVC):
  Location: {self.calculation_results['Evc_km']:.3f} km
  Elevation: {self.calculation_results['H_Evc']:.3f} m

Midpoint Elevation: {self.calculation_results['H_mid']:.3f} m

Initial Grade (g1): {self.calculation_results['g1']:.2f}%
Final Grade (g2): {self.calculation_results['g2']:.2f}%
"""
        
        self.summary_text.insert(1.0, summary)
        
        # Display station data in table
        for data in self.station_data:
            self.tree.insert('', tk.END, values=(
                f"{data['Station (km)']:.3f}",
                f"{data['Distance from BVC (m)']}",
                f"{data.get('Tangent Elevation (m)', 0):.3f}",
                f"{data.get('Offset (y) (m)', 0):.4f}",
                f"{data['Elevation (m)']:.3f}"
            ))
    
    def export_to_excel(self):
        if self.calculation_results is None:
            messagebox.showwarning("No Data", "Please calculate first before exporting.")
            return
        
        # Ask for file location
        filename = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
            initialfile=f"Vertical_Curve_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        )
        
        if not filename:
            return
        
        try:
            with pd.ExcelWriter(filename, engine='openpyxl') as writer:
                # Check if L-only calculation
                if self.calculation_results.get('l_only', False):
                    # Summary sheet for L-only
                    summary_data = {
                        'Parameter': [
                            'Curve Type', 'Design Speed (km/h)', 'K-value', 'Grade Change (a) (%)',
                            'Allowable Minimum Length (L) (m)', 'Initial Grade g1 (%)', 'Final Grade g2 (%)'
                        ],
                        'Value': [
                            self.calculation_results['curve_type'],
                            self.calculation_results['V'],
                            self.calculation_results['K'],
                            round(self.calculation_results['a'], 2),
                            self.calculation_results['L'],
                            round(self.calculation_results['g1'], 2),
                            round(self.calculation_results['g2'], 2)
                        ]
                    }
                    df_summary = pd.DataFrame(summary_data)
                    df_summary.to_excel(writer, sheet_name='Summary', index=False)
                else:
                    # Summary sheet for full calculation
                    e_value = self.calculation_results.get('e', self.calculation_results.get('a', 0) * self.calculation_results['L'] / 800)
                    summary_data = {
                        'Parameter': [
                            'Curve Type', 'Design Speed (km/h)', 'K-value', 'Grade Change (a) (%)',
                            'Length of Vertical Curve (L) (m)', 'Midpoint Offset (e) (m)',
                            'VPI Location (km)', 'VPI Elevation (m)',
                            'BVC Location (km)', 'BVC Elevation (m)', 'EVC Location (km)', 'EVC Elevation (m)',
                            'Midpoint Elevation (m)', 'Initial Grade g1 (%)', 'Final Grade g2 (%)'
                        ],
                        'Value': [
                            self.calculation_results['curve_type'],
                            self.calculation_results['V'],
                            self.calculation_results['K'],
                            round(self.calculation_results['a'], 2),
                            self.calculation_results['L'],
                            round(e_value, 4),
                            self.calculation_results['km_VPI'],
                            round(self.calculation_results['H_VPI'], 3),
                            round(self.calculation_results['Bvc_km'], 3),
                            round(self.calculation_results['H_Bvc'], 3),
                            round(self.calculation_results['Evc_km'], 3),
                            round(self.calculation_results['H_Evc'], 3),
                            round(self.calculation_results['H_mid'], 3),
                            round(self.calculation_results['g1'], 2),
                            round(self.calculation_results['g2'], 2)
                        ]
                    }
                    df_summary = pd.DataFrame(summary_data)
                    df_summary.to_excel(writer, sheet_name='Summary', index=False)
                    
                    # Station data sheet (only for full calculation)
                    if self.station_data:
                        df_stations = pd.DataFrame(self.station_data)
                        df_stations.to_excel(writer, sheet_name='Station Data', index=False)
            
            messagebox.showinfo("Success", f"Data exported successfully to:\n{filename}")
        except Exception as e:
            messagebox.showerror("Export Error", f"Failed to export to Excel:\n{str(e)}")
    
    def clear_results(self):
        self.summary_text.delete(1.0, tk.END)
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.calculation_results = None
        self.station_data = []

def main():
    root = tk.Tk()
    app = VerticalCurveCalculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()
