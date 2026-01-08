#conda QT6_AS
import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QDoubleSpinBox, QComboBox, QPushButton, QGroupBox
)
from PyQt6.QtCore import Qt, QTimer
import numpy as np
import matplotlib.pyplot as plt
#from matplotlib.backends.backend_qt6agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas

# Import the simulation core functions
from simulation_core import Spectrum_analyser, set_marker

class SpectrumAnalyzerApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Simulateur d'Analyseur de Spectre RF")
        self.setGeometry(100, 100, 1200, 800) # Initial window size

        self.animation_timer = QTimer(self)
        self.animation_timer.timeout.connect(self.animate_sweep)

        self.fv = np.array([])
        self.sif = np.array([])
        self.old_fv = np.array([])
        self.old_sif = np.array([])
        self.marqueur = []
        self.old_marqueur = []
        self.animation_index = 0
        self.cursor_line = None

        self.sig_in_options = {
            "Cas 0": [(800.0,-200)],
            "Cas 1": [(800.0, 0.0),(1600.0,-35.0),(2400.0,-50.0)],
            "Cas 2": [(800.0, -20.0), (801.0, -20.0)],
            "Cas 3": [(800.0, -20.0), (801.0, -80.0)]
        }

        self.init_ui()
        self.init_simulation_params()
        self.start_sweep(settings_changed=True) # Initial plot

    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)

        # --- Left side: Plot (80%) ---
        self.figure, self.ax = plt.subplots(figsize=(10, 6))
        self.canvas = FigureCanvas(self.figure)
        main_layout.addWidget(self.canvas, 8) # Stretch factor 8

        # --- Right side: Controls (20%) ---
        control_layout = QVBoxLayout()
        control_layout.setAlignment(Qt.AlignmentFlag.AlignTop) # Align controls to the top

        # FC control
        fc_label = QLabel("Fréquence Centrale (MHz):")
        self.fc_spinbox = QDoubleSpinBox()
        self.fc_spinbox.setRange(0.0, 3000.0)
        self.fc_spinbox.setValue(1500.0)
        self.fc_spinbox.setSingleStep(10.0)
        self.fc_spinbox.setDecimals(1)
        self.fc_spinbox.valueChanged.connect(lambda: self.start_sweep(settings_changed=True))
        control_layout.addWidget(fc_label)
        control_layout.addWidget(self.fc_spinbox)

        # Span control
        span_label = QLabel("Span (MHz):")
        self.span_spinbox = QDoubleSpinBox()
        self.span_spinbox.setRange(0.1, 3000.0)
        self.span_spinbox.setValue(3000.0)
        self.span_spinbox.setSingleStep(100.0)
        self.span_spinbox.setDecimals(1)
        self.span_spinbox.valueChanged.connect(lambda: self.start_sweep(settings_changed=True))
        control_layout.addWidget(span_label)
        control_layout.addWidget(self.span_spinbox)

        # Ref. Lev. control
        ref_lev_label = QLabel("Ref. Lev. (dBm):")
        self.ref_lev_spinbox = QDoubleSpinBox()
        self.ref_lev_spinbox.setRange(-100.0, 30.0)
        self.ref_lev_spinbox.setValue(20.0) # Default value
        self.ref_lev_spinbox.setSingleStep(1.0)
        self.ref_lev_spinbox.setDecimals(1)
        self.ref_lev_spinbox.valueChanged.connect(lambda: self.start_sweep(settings_changed=True))
        control_layout.addWidget(ref_lev_label)
        control_layout.addWidget(self.ref_lev_spinbox)

        # RBW control
        rbw_label = QLabel("RBW (MHz):")
        self.rbw_combobox = QComboBox()
        self.rbw_combobox.addItems(["10", "5", "3", "1", "0.5", "0.3", "0.1"])
        self.rbw_combobox.setCurrentText("10") # Default value
        self.rbw_combobox.currentIndexChanged.connect(lambda: self.start_sweep(settings_changed=True))
        control_layout.addWidget(rbw_label)
        control_layout.addWidget(self.rbw_combobox)

        # VBW control
        vbw_label = QLabel("VBW (KHz):")
        self.vbw_combobox = QComboBox()
        self.vbw_combobox.addItems(["1000", "100", "10", "1", "0.1"])
        self.vbw_combobox.setCurrentText("1000") # Default value
        self.vbw_combobox.currentIndexChanged.connect(lambda: self.start_sweep(settings_changed=True))
        control_layout.addWidget(vbw_label)
        control_layout.addWidget(self.vbw_combobox)

        # Att control
        att_label = QLabel("Att (dB):")
        self.att_combobox = QComboBox()
        self.att_combobox.addItems(["30", "20", "10", "0.0"])
        self.att_combobox.setCurrentText("30") # Default value
        self.att_combobox.currentIndexChanged.connect(lambda: self.start_sweep(settings_changed=True))
        control_layout.addWidget(att_label)
        control_layout.addWidget(self.att_combobox)

        # Marker 2 control
        fm2_label = QLabel("Marker 2 (MHz):")
        self.fm2_spinbox = QDoubleSpinBox()
        self.fm2_spinbox.setRange(0.0, 3000.0)
        self.fm2_spinbox.setSingleStep(1.0) # A reasonable step
        self.fm2_spinbox.setDecimals(1)
        self.fm2_spinbox.valueChanged.connect(lambda: self.start_sweep(settings_changed=True))
        control_layout.addWidget(fm2_label)
        control_layout.addWidget(self.fm2_spinbox)

        # Marker Info Box
        marker_groupbox = QGroupBox("Markers")
        marker_layout = QVBoxLayout()
        self.marker_info_label = QLabel("Marker 1: --\nMarker 2: --")
        self.marker_info_label.setAlignment(Qt.AlignmentFlag.AlignLeft)
        marker_layout.addWidget(self.marker_info_label)
        marker_groupbox.setLayout(marker_layout)
        control_layout.addWidget(marker_groupbox)

        control_layout.addStretch(1)

        # Signal IN control
        sig_in_label = QLabel("Signal IN:")
        self.sig_in_combobox = QComboBox()
        self.sig_in_combobox.addItems(list(self.sig_in_options.keys()))
        self.sig_in_combobox.setCurrentIndex(0)
        self.sig_in_combobox.currentIndexChanged.connect(lambda: self.start_sweep(settings_changed=True))
        control_layout.addWidget(sig_in_label)
        control_layout.addWidget(self.sig_in_combobox)

        # PRESET button
        self.preset_button = QPushButton("PRESET")
        self.preset_button.setStyleSheet("background-color: green; color: white;")
        self.preset_button.clicked.connect(self.reset_to_defaults)
        control_layout.addWidget(self.preset_button)

        main_layout.addLayout(control_layout, 2) # Stretch factor 2

    def init_simulation_params(self):
        # Default parameters from original simule_AS.py main function
        self.sig_in = self.sig_in_options["Cas 1"] # Default to Cas 1
        self.rbw = 10.0
        self.Att = 30.0
        self.ref_lev = 20.0
        self.vbw = 1000.0
        self.fm2 = 600.0 # Second marker frequency
        self.sweept_time = 1.0 # Initial value, will be updated by simulation

        # Set initial values for spinboxes
        initial_fc = 1500.0 # (0 + 3000) / 2 from original main
        initial_span = 3000.0 # 3000 - 0 from original main
        self.fc_spinbox.setValue(initial_fc)
        self.span_spinbox.setValue(initial_span)
        self.ref_lev_spinbox.setValue(self.ref_lev)
        self.rbw_combobox.setCurrentText(str(self.rbw))
        self.vbw_combobox.setCurrentText(str(self.vbw))
        self.att_combobox.setCurrentText(str(self.Att))
        self.fm2_spinbox.setValue(self.fc_spinbox.value())
        self.sig_in_combobox.setCurrentIndex(0)

    def reset_to_defaults(self):
        self.fc_spinbox.setValue(1500.0)
        self.span_spinbox.setValue(3000.0)
        self.ref_lev_spinbox.setValue(20.0)
        self.rbw_combobox.setCurrentText("10")
        self.vbw_combobox.setCurrentText("1000")
        self.att_combobox.setCurrentText("30")
        self.fm2_spinbox.setValue(1500.0)
        self.sig_in_combobox.setCurrentIndex(0)
        self.start_sweep(settings_changed=True)

    def start_sweep(self, settings_changed=False):
        self.animation_timer.stop()

        if self.cursor_line:
            self.cursor_line.remove()
            self.cursor_line = None

        if not settings_changed and self.fv.size > 0:
            self.old_fv = self.fv
            self.old_sif = self.sif
            self.old_marqueur = self.marqueur
        else:
            self.old_fv = np.array([])
            self.old_sif = np.array([])
            self.old_marqueur = []

        fc = self.fc_spinbox.value()
        span = self.span_spinbox.value()
        ref_lev = self.ref_lev_spinbox.value()
        rbw = float(self.rbw_combobox.currentText())
        vbw = float(self.vbw_combobox.currentText())
        Att = float(self.att_combobox.currentText())
        fm2 = self.fm2_spinbox.value()
        
        selected_sig_in = self.sig_in_combobox.currentText()
        self.sig_in = self.sig_in_options[selected_sig_in]

        setup = {
            'fc': fc, 'span': span, 'rbw': rbw, 'vbw': vbw, 'Att': Att, 'ref_lev': ref_lev
        }

        self.fv, self.sif, swt, self.pb = Spectrum_analyser(self.sig_in, **setup)
        self.sweept_time = swt
        self.marqueur = set_marker(self.fv, self.sif, fm2)

        # Update marker text box
        if len(self.marqueur) > 0:
            Pm1, fm1 = self.marqueur[0]
            Pm2, fm2_val = self.marqueur[1]
            marker_text = f"Marker 1 (Peak):\n{fm1:.2f} MHz / {Pm1:.2f} dBm\n\nMarker 2 (User):\n{fm2_val:.2f} MHz / {Pm2:.2f} dBm"
            self.marker_info_label.setText(marker_text)

        self.ax.clear()

        if self.old_fv.size > 0:
            self.ax.plot(self.old_fv, self.old_sif, color='gray', alpha=0.5)
            if len(self.old_marqueur) > 0:
                Pm1, fm1 = self.old_marqueur[0]
                Pm2, fm2_val = self.old_marqueur[1]
                self.ax.plot(fm1, Pm1, '+r')
                self.ax.plot(fm2_val, Pm2, '+r')

        fmin = fc - span / 2
        fmax = fc + span / 2
        xsc = np.linspace(fmin, fmax, 11)
        ysc = np.linspace(ref_lev - 100, ref_lev, 11)
        self.ax.set_xticks(xsc)
        self.ax.set_yticks(ysc)
        self.ax.set_ylim(ref_lev - 100, ref_lev)
        self.ax.set_xlim(fmin, fmax)
        self.ax.grid(True)

        txt = f"Center Freq: {fc:.1f}MHz\nSPAN: {span:.1f}MHz\nRef. Lev.: {ref_lev:.1f}dBm\nRBW: {rbw}MHz\nVBW: {vbw}KHz\nAtt: {Att:.1f}dB"
        self.ax.text(0.02, 0.98, txt, transform=self.ax.transAxes,
                     verticalalignment='top', bbox=dict(boxstyle='round,pad=0.5', fc='wheat', alpha=0.5))

        if self.pb:
            self.ax.text(0.5, 0.05, "WARNING SWT", transform=self.ax.transAxes,
                         color='red', horizontalalignment='center', verticalalignment='bottom')

        self.animation_index = 0
        self.trace_line, = self.ax.plot([], [], 'b')

        num_points = len(self.fv)
        if num_points > 0:
            interval = self.sweept_time * 1000 / num_points
            self.animation_timer.start(int(interval))

    def animate_sweep(self):
        if self.animation_index < len(self.fv):
            self.trace_line.set_data(self.fv[:self.animation_index+1], self.sif[:self.animation_index+1])

            if self.cursor_line:
                self.cursor_line.remove()
            
            self.cursor_line = self.ax.axvline(self.fv[self.animation_index], color='r', alpha=0.5)

            self.canvas.draw_idle()
            self.animation_index += 1
        else:
            self.animation_timer.stop()
            if self.cursor_line:
                self.cursor_line.remove()
                self.cursor_line = None
            self.canvas.draw()
            self.start_sweep(settings_changed=False) # loop

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = SpectrumAnalyzerApp()
    ex.show()
    sys.exit(app.exec())
