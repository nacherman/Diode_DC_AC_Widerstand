import tkinter as tk
from tkinter import ttk, messagebox
import decimal

# Setze die Präzision auf 30 Dezimalstellen
decimal.getcontext().prec = 30

class WiderstandsRechner:
    def __init__(self, root):
        self.root = root
        self.root.title("Berechnung von Gleich- und Wechselstromwiderstand")
        self.root.geometry("600x400")

        # Titel
        self.label_title = tk.Label(root, text="Berechnung von Gleich- und Wechselstromwiderstand", font=("Arial", 16, "bold"))
        self.label_title.pack(pady=10)

        # Frame für Auswahl der Formel
        self.formula_frame = tk.Frame(root)
        self.formula_frame.pack(pady=10)

        self.label_formula = tk.Label(self.formula_frame, text="Wähle die zu berechnende Formel:", font=("Arial", 12))
        self.label_formula.pack()

        self.formula_var = tk.StringVar()
        self.formula_var.set("R_F")  # Standardauswahl
        tk.Radiobutton(self.formula_frame, text="Gleichstromwiderstand R_F", variable=self.formula_var, value="R_F", font=("Arial", 10), command=self.update_formula_selection).pack(side="left", padx=10)
        tk.Radiobutton(self.formula_frame, text="Wechselstromwiderstand r_D", variable=self.formula_var, value="r_D", font=("Arial", 10), command=self.update_formula_selection).pack(side="left", padx=10)

        # Frame für Auswahl der zu berechnenden Größe
        self.selection_frame = tk.Frame(root)
        self.selection_frame.pack(pady=10)

        self.label_select = tk.Label(self.selection_frame, text="Wähle die zu berechnende Größe:", font=("Arial", 12))
        self.label_select.pack()

        self.selected_var = tk.StringVar()
        self.selected_var.set("R_F")  # Standardauswahl
        self.selected_var.trace("w", self.update_inputs)  # Aktualisiere Eingabefelder bei Änderung der Auswahl
        self.radio_buttons = []

        # Frame für Eingabefelder
        self.input_frame = tk.Frame(root)
        self.input_frame.pack(pady=10)

        self.entries = {}
        self.unit_vars = {
            "R_F": tk.StringVar(value="Ω"),
            "U_F": tk.StringVar(value="V"),
            "I_F": tk.StringVar(value="A"),
            "r_D": tk.StringVar(value="Ω"),
            "ΔU_F": tk.StringVar(value="V"),
            "ΔI_F": tk.StringVar(value="A")
        }
        self.labels = {
            "R_F": "Gleichstromwiderstand R_F",
            "U_F": "Spannung U_F",
            "I_F": "Strom I_F",
            "r_D": "Wechselstromwiderstand r_D",
            "ΔU_F": "Spannungsänderung ΔU_F",
            "ΔI_F": "Stromänderung ΔI_F"
        }

        # Frame für Signifikante Stellen
        self.precision_frame = tk.Frame(root)
        self.precision_frame.pack(pady=5)
        tk.Label(self.precision_frame, text="Signifikante Stellen für Anzeige:", font=("Arial", 10)).pack(side="left")
        self.precision_entry = tk.Entry(self.precision_frame, font=("Arial", 10), width=5)
        self.precision_entry.insert(0, "4")
        self.precision_entry.pack(side="left", padx=5)

        # Frame für Beispiel-Button
        self.example_frame = tk.Frame(root)
        self.example_frame.pack(pady=5)
        self.example_button = tk.Button(self.example_frame, text="Beispiel", command=self.show_example)
        self.example_button.pack()

        # Frame für Ergebnis und Buttons
        self.result_frame = tk.Frame(root)
        self.result_frame.pack(pady=10, fill="both", expand=True)

        self.result_label = tk.Label(self.result_frame, text="", font=("Arial", 12))
        self.result_label.pack(pady=5)

        self.button_frame = tk.Frame(self.result_frame)
        self.button_frame.pack(pady=5)

        self.calculate_button = tk.Button(self.button_frame, text="Berechnen", command=self.calculate)
        self.calculate_button.pack(side="left", padx=5)

        self.explain_button = tk.Button(self.button_frame, text="Erklären", command=self.explain, state="disabled")
        self.explain_button.pack(side="left", padx=5)

        self.last_result = None
        self.last_inputs = {}
        self.converted_inputs = {}

        self.update_formula_selection()

    def update_formula_selection(self, event=None):
        # Auswahl der zu berechnenden Größe basierend auf der gewählten Formel
        for widget in self.selection_frame.winfo_children():
            if widget != self.label_select:
                widget.destroy()

        self.radio_buttons = []

        formula = self.formula_var.get()
        if formula == "R_F":
            variables = ["R_F", "U_F", "I_F"]
        else:  # r_D
            variables = ["r_D", "ΔU_F", "ΔI_F"]

        for var in variables:
            rb = tk.Radiobutton(self.selection_frame, text=self.labels[var], variable=self.selected_var, value=var, font=("Arial", 10))
            rb.pack(side="left", padx=5)
            self.radio_buttons.append(rb)

        # Standardauswahl setzen
        self.selected_var.set(variables[0])
        self.update_inputs()

    def update_inputs(self, *args):
        for widget in self.input_frame.winfo_children():
            widget.destroy()

        self.entries = {}
        formula = self.formula_var.get()
        selected = self.selected_var.get()
        if formula == "R_F":
            variables = ["R_F", "U_F", "I_F"]
        else:  # r_D
            variables = ["r_D", "ΔU_F", "ΔI_F"]

        for var in variables:
            frame = tk.Frame(self.input_frame)
            frame.pack(fill="x", pady=2)

            label = tk.Label(frame, text=self.labels[var], font=("Arial", 10), anchor="w")
            label.pack(side="left", fill="x", expand=True)

            entry = tk.Entry(frame, font=("Arial", 10), width=15)
            # Deaktiviere das Eingabefeld für die gesuchte Größe
            if var == selected:
                entry.config(state="disabled")
            entry.pack(side="left", padx=5)
            self.entries[var] = entry

            # Dropdown-Menü für die Einheit direkt neben dem Eingabefeld
            if var in ["R_F", "r_D"]:
                unit_dropdown = ttk.Combobox(frame, textvariable=self.unit_vars[var], values=["kΩ", "Ω", "mΩ"], state="readonly", width=5)
                unit_dropdown.pack(side="left", padx=5)
            elif var in ["U_F", "ΔU_F"]:
                unit_dropdown = ttk.Combobox(frame, textvariable=self.unit_vars[var], values=["kV", "V", "mV", "µV"], state="readonly", width=5)
                unit_dropdown.pack(side="left", padx=5)
            elif var in ["I_F", "ΔI_F"]:
                unit_dropdown = ttk.Combobox(frame, textvariable=self.unit_vars[var], values=["A", "mA", "µA"], state="readonly", width=5)
                unit_dropdown.pack(side="left", padx=5)

    def get_unit(self, var):
        return self.unit_vars[var].get()

    def convert_to_base_unit(self, value, unit, var_type):
        """Konvertiert den Wert in die Basiseinheit (V, Ω, A)."""
        value = decimal.Decimal(str(value))
        if var_type == "voltage":  # Spannung
            if unit == "kV":
                return value * decimal.Decimal("1000")
            elif unit == "V":
                return value
            elif unit == "mV":
                return value / decimal.Decimal("1000")
            elif unit == "µV":
                return value / decimal.Decimal("1000000")
        elif var_type == "resistance":  # Widerstand
            if unit == "kΩ":
                return value * decimal.Decimal("1000")
            elif unit == "Ω":
                return value
            elif unit == "mΩ":
                return value / decimal.Decimal("1000")
        elif var_type == "current":  # Strom
            if unit == "A":
                return value
            elif unit == "mA":
                return value / decimal.Decimal("1000")
            elif unit == "µA":
                return value / decimal.Decimal("1000000")
        return value

    def convert_from_base_unit(self, value, unit, var_type):
        """Konvertiert den Wert aus der Basiseinheit in die gewählte Einheit."""
        value = decimal.Decimal(str(value))
        if var_type == "voltage":  # Spannung
            if unit == "kV":
                return value / decimal.Decimal("1000")
            elif unit == "V":
                return value
            elif unit == "mV":
                return value * decimal.Decimal("1000")
            elif unit == "µV":
                return value * decimal.Decimal("1000000")
        elif var_type == "resistance":  # Widerstand
            if unit == "kΩ":
                return value / decimal.Decimal("1000")
            elif unit == "Ω":
                return value
            elif unit == "mΩ":
                return value * decimal.Decimal("1000")
        elif var_type == "current":  # Strom
            if unit == "A":
                return value
            elif unit == "mA":
                return value * decimal.Decimal("1000")
            elif unit == "µA":
                return value * decimal.Decimal("1000000")
        return value

    def calculate(self):
        selected = self.selected_var.get()
        formula = self.formula_var.get()
        if not selected:
            messagebox.showerror("Fehler", "Bitte wähle eine zu berechnende Größe aus.")
            return

        try:
            # Eingaben aus den Feldern holen (außer der gesuchten Größe)
            inputs = {}
            for var, entry in self.entries.items():
                if var != selected:  # Ignoriere das Feld der gesuchten Größe
                    value = entry.get().strip()
                    if value:
                        inputs[var] = decimal.Decimal(value)

            # Prüfen, ob alle benötigten Werte vorhanden sind (außer der gesuchten Größe)
            required_vars = set()
            if formula == "R_F":
                required_vars = {"R_F", "U_F", "I_F"}
            else:  # r_D
                required_vars = {"r_D", "ΔU_F", "ΔI_F"}
            required_vars.remove(selected)  # Entferne die gesuchte Größe aus den erforderlichen Eingaben

            missing_vars = required_vars - set(inputs.keys())
            if missing_vars:
                raise ValueError(f"Bitte gib Werte für {', '.join(missing_vars)} ein.")

            # Werte in Basiseinheiten umrechnen
            if "U_F" in inputs:
                inputs["U_F"] = self.convert_to_base_unit(inputs["U_F"], self.unit_vars["U_F"].get(), "voltage")
            if "ΔU_F" in inputs:
                inputs["ΔU_F"] = self.convert_to_base_unit(inputs["ΔU_F"], self.unit_vars["ΔU_F"].get(), "voltage")
            if "R_F" in inputs:
                inputs["R_F"] = self.convert_to_base_unit(inputs["R_F"], self.unit_vars["R_F"].get(), "resistance")
            if "r_D" in inputs:
                inputs["r_D"] = self.convert_to_base_unit(inputs["r_D"], self.unit_vars["r_D"].get(), "resistance")
            if "I_F" in inputs:
                inputs["I_F"] = self.convert_to_base_unit(inputs["I_F"], self.unit_vars["I_F"].get(), "current")
            if "ΔI_F" in inputs:
                inputs["ΔI_F"] = self.convert_to_base_unit(inputs["ΔI_F"], self.unit_vars["ΔI_F"].get(), "current")

            # Werte speichern für Erklärung (in der eingegebenen Einheit)
            self.last_inputs = {var: decimal.Decimal(str(value)) for var, value in inputs.items()}
            self.converted_inputs = inputs.copy()

            # Berechnung (in Basiseinheiten)
            if formula == "R_F":
                if selected == "R_F":
                    U_F = inputs["U_F"]
                    I_F = inputs["I_F"]
                    result = U_F / I_F  # Ergebnis in Ohm
                elif selected == "U_F":
                    R_F = inputs["R_F"]
                    I_F = inputs["I_F"]
                    result = R_F * I_F  # Ergebnis in Volt
                elif selected == "I_F":
                    U_F = inputs["U_F"]
                    R_F = inputs["R_F"]
                    result = U_F / R_F  # Ergebnis in Ampere
            else:  # r_D
                if selected == "r_D":
                    Delta_U_F = inputs["ΔU_F"]
                    Delta_I_F = inputs["ΔI_F"]
                    result = Delta_U_F / Delta_I_F  # Ergebnis in Ohm
                elif selected == "ΔU_F":
                    r_D = inputs["r_D"]
                    Delta_I_F = inputs["ΔI_F"]
                    result = r_D * Delta_I_F  # Ergebnis in Volt
                elif selected == "ΔI_F":
                    Delta_U_F = inputs["ΔU_F"]
                    r_D = inputs["r_D"]
                    result = Delta_U_F / r_D  # Ergebnis in Ampere

            # Ergebnis in die gewählte Einheit umrechnen
            if selected in ["U_F", "ΔU_F"]:
                result = self.convert_from_base_unit(result, self.unit_vars[selected].get(), "voltage")
            elif selected in ["R_F", "r_D"]:
                result = self.convert_from_base_unit(result, self.unit_vars[selected].get(), "resistance")
            elif selected in ["I_F", "ΔI_F"]:
                result = self.convert_from_base_unit(result, self.unit_vars[selected].get(), "current")

            # Runden für die Anzeige
            precision = int(self.precision_entry.get())
            rounded_result = round(float(result), precision)
            self.result_label.config(text=f"{selected} = {rounded_result} {self.get_unit(selected)}")
            self.last_result = result
            self.explain_button.config(state="normal")

            # Ergebnisse in die Felder schreiben (nur für die gesuchte Größe)
            self.entries[selected].config(state="normal")  # Aktiviere das Feld kurzzeitig
            self.entries[selected].delete(0, tk.END)
            self.entries[selected].insert(0, f"{rounded_result}")
            self.entries[selected].config(state="disabled")  # Deaktiviere das Feld wieder

        except ValueError as e:
            messagebox.showerror("Fehler", str(e))
        except decimal.InvalidOperation:
            messagebox.showerror("Fehler", "Ungültige Eingabe. Bitte gib numerische Werte ein.")
        except decimal.DivisionByZero:
            messagebox.showerror("Fehler", "Division durch Null ist nicht erlaubt.")

    def explain(self):
        if self.last_result is None:
            return

        selected = self.selected_var.get()
        formula = self.formula_var.get()
        inputs = self.last_inputs  # Werte in der eingegebenen Einheit
        converted_inputs = self.converted_inputs  # Werte in Basiseinheiten
        explain_window = tk.Toplevel(self.root)
        explain_window.title("Erklärung des Lösungswegs")
        explain_window.geometry("600x400")

        text = tk.Text(explain_window, font=("Arial", 10))
        text.pack(pady=10, padx=10, fill="both", expand=True)

        # Grundformel
        text.insert(tk.END, "Grundformel:\n")
        if formula == "R_F":
            text.insert(tk.END, "R_F = U_F / I_F\n\n")
        else:  # r_D
            text.insert(tk.END, "r_D = ΔU_F / ΔI_F\n\n")

        # Umrechnung der Eingaben in Basiseinheiten
        text.insert(tk.END, "Umrechnung der Eingaben in Basiseinheiten:\n")
        if formula == "R_F":
            if "U_F" in inputs:
                U_F_input = inputs["U_F"]
                U_F_converted = converted_inputs["U_F"]
                text.insert(tk.END, f"U_F = {U_F_input} {self.unit_vars['U_F'].get()} = {U_F_converted} V\n")
            if "I_F" in inputs:
                I_F_input = inputs["I_F"]
                I_F_converted = converted_inputs["I_F"]
                text.insert(tk.END, f"I_F = {I_F_input} {self.unit_vars['I_F'].get()} = {I_F_converted} A\n")
            if "R_F" in inputs:
                R_F_input = inputs["R_F"]
                R_F_converted = converted_inputs["R_F"]
                text.insert(tk.END, f"R_F = {R_F_input} {self.unit_vars['R_F'].get()} = {R_F_converted} Ω\n")
        else:  # r_D
            if "ΔU_F" in inputs:
                Delta_U_F_input = inputs["ΔU_F"]
                Delta_U_F_converted = converted_inputs["ΔU_F"]
                text.insert(tk.END, f"ΔU_F = {Delta_U_F_input} {self.unit_vars['ΔU_F'].get()} = {Delta_U_F_converted} V\n")
            if "ΔI_F" in inputs:
                Delta_I_F_input = inputs["ΔI_F"]
                Delta_I_F_converted = converted_inputs["ΔI_F"]
                text.insert(tk.END, f"ΔI_F = {Delta_I_F_input} {self.unit_vars['ΔI_F'].get()} = {Delta_I_F_converted} A\n")
            if "r_D" in inputs:
                r_D_input = inputs["r_D"]
                r_D_converted = converted_inputs["r_D"]
                text.insert(tk.END, f"r_D = {r_D_input} {self.unit_vars['r_D'].get()} = {r_D_converted} Ω\n")
        text.insert(tk.END, "\n")

        # Umgeformte Formel
        text.insert(tk.END, "Umgeformte Formel:\n")
        if formula == "R_F":
            if selected == "R_F":
                text.insert(tk.END, "R_F = U_F / I_F\n")
            elif selected == "U_F":
                text.insert(tk.END, "U_F = R_F * I_F\n")
            elif selected == "I_F":
                text.insert(tk.END, "I_F = U_F / R_F\n")
        else:  # r_D
            if selected == "r_D":
                text.insert(tk.END, "r_D = ΔU_F / ΔI_F\n")
            elif selected == "ΔU_F":
                text.insert(tk.END, "ΔU_F = r_D * ΔI_F\n")
            elif selected == "ΔI_F":
                text.insert(tk.END, "ΔI_F = ΔU_F / r_D\n")
        text.insert(tk.END, "\n")

        # Formel mit Zahlenwerten (in Basiseinheiten)
        text.insert(tk.END, "Formel mit Zahlenwerten (in Basiseinheiten):\n")
        if formula == "R_F":
            if selected == "R_F":
                U_F = converted_inputs["U_F"]
                I_F = converted_inputs["I_F"]
                text.insert(tk.END, f"R_F = {U_F} V / {I_F} A\n")
            elif selected == "U_F":
                R_F = converted_inputs["R_F"]
                I_F = converted_inputs["I_F"]
                text.insert(tk.END, f"U_F = {R_F} Ω * {I_F} A\n")
            elif selected == "I_F":
                U_F = converted_inputs["U_F"]
                R_F = converted_inputs["R_F"]
                text.insert(tk.END, f"I_F = {U_F} V / {R_F} Ω\n")
        else:  # r_D
            if selected == "r_D":
                Delta_U_F = converted_inputs["ΔU_F"]
                Delta_I_F = converted_inputs["ΔI_F"]
                text.insert(tk.END, f"r_D = {Delta_U_F} V / {Delta_I_F} A\n")
            elif selected == "ΔU_F":
                r_D = converted_inputs["r_D"]
                Delta_I_F = converted_inputs["ΔI_F"]
                text.insert(tk.END, f"ΔU_F = {r_D} Ω * {Delta_I_F} A\n")
            elif selected == "ΔI_F":
                Delta_U_F = converted_inputs["ΔU_F"]
                r_D = converted_inputs["r_D"]
                text.insert(tk.END, f"ΔI_F = {Delta_U_F} V / {r_D} Ω\n")
        text.insert(tk.END, "\n")

        # Ergebnis (in der gewählten Einheit)
        text.insert(tk.END, "Ergebnis:\n")
        precision = int(self.precision_entry.get())
        rounded_result = round(float(self.last_result), precision)
        text.insert(tk.END, f"{selected} = {rounded_result} {self.get_unit(selected)}\n")

    def show_example(self):
        selected = self.selected_var.get()
        formula = self.formula_var.get()
        if not selected:
            messagebox.showerror("Fehler", "Bitte wähle eine zu berechnende Größe aus.")
            return

        example_window = tk.Toplevel(self.root)
        example_window.title("Beispiel")
        example_window.geometry("600x400")

        text = tk.Text(example_window, font=("Arial", 10))
        text.pack(pady=10, padx=10, fill="both", expand=True)

        # Beispielwerte (in der gewählten Einheit)
        if formula == "R_F":
            example_inputs = {
                "R_F": decimal.Decimal("100"),
                "U_F": decimal.Decimal("10"),
                "I_F": decimal.Decimal("0.1")
            }
        else:  # r_D
            example_inputs = {
                "r_D": decimal.Decimal("50"),
                "ΔU_F": decimal.Decimal("0.5"),
                "ΔI_F": decimal.Decimal("0.01")
            }

        text.insert(tk.END, f"Beispiel für die Berechnung von {selected}:\n\n")
        text.insert(tk.END, "Gegebene Werte:\n")
        for var, value in example_inputs.items():
            if var != selected:
                unit = self.get_unit(var)
                text.insert(tk.END, f"{var} = {value} {unit}\n")

        text.insert(tk.END, "\nGrundformel:\n")
        if formula == "R_F":
            text.insert(tk.END, "R_F = U_F / I_F\n\n")
        else:  # r_D
            text.insert(tk.END, "r_D = ΔU_F / ΔI_F\n\n")

        # Umrechnung der Beispielwerte in Basiseinheiten
        converted_example_inputs = {}
        for var, value in example_inputs.items():
            if var in ["U_F", "ΔU_F"]:
                converted_example_inputs[var] = self.convert_to_base_unit(value, self.unit_vars[var].get(), "voltage")
            elif var in ["R_F", "r_D"]:
                converted_example_inputs[var] = self.convert_to_base_unit(value, self.unit_vars[var].get(), "resistance")
            elif var in ["I_F", "ΔI_F"]:
                converted_example_inputs[var] = self.convert_to_base_unit(value, self.unit_vars[var].get(), "current")

        text.insert(tk.END, "Umrechnung der Eingaben in Basiseinheiten:\n")
        for var, value in example_inputs.items():
            if var != selected:
                converted_value = converted_example_inputs[var]
                if var in ["U_F", "ΔU_F"]:
                    text.insert(tk.END, f"{var} = {value} {self.get_unit(var)} = {converted_value} V\n")
                elif var in ["R_F", "r_D"]:
                    text.insert(tk.END, f"{var} = {value} {self.get_unit(var)} = {converted_value} Ω\n")
                elif var in ["I_F", "ΔI_F"]:
                    text.insert(tk.END, f"{var} = {value} {self.get_unit(var)} = {converted_value} A\n")
        text.insert(tk.END, "\n")

        text.insert(tk.END, "Umgeformte Formel:\n")
        if formula == "R_F":
            if selected == "R_F":
                text.insert(tk.END, "R_F = U_F / I_F\n")
                U_F = converted_example_inputs["U_F"]
                I_F = converted_example_inputs["I_F"]
                text.insert(tk.END, f"R_F = {U_F} V / {I_F} A\n")
            elif selected == "U_F":
                text.insert(tk.END, "U_F = R_F * I_F\n")
                R_F = converted_example_inputs["R_F"]
                I_F = converted_example_inputs["I_F"]
                text.insert(tk.END, f"U_F = {R_F} Ω * {I_F} A\n")
            elif selected == "I_F":
                text.insert(tk.END, "I_F = U_F / R_F\n")
                U_F = converted_example_inputs["U_F"]
                R_F = converted_example_inputs["R_F"]
                text.insert(tk.END, f"I_F = {U_F} V / {R_F} Ω\n")
        else:  # r_D
            if selected == "r_D":
                text.insert(tk.END, "r_D = ΔU_F / ΔI_F\n")
                Delta_U_F = converted_example_inputs["ΔU_F"]
                Delta_I_F = converted_example_inputs["ΔI_F"]
                text.insert(tk.END, f"r_D = {Delta_U_F} V / {Delta_I_F} A\n")
            elif selected == "ΔU_F":
                text.insert(tk.END, "ΔU_F = r_D * ΔI_F\n")
                r_D = converted_example_inputs["r_D"]
                Delta_I_F = converted_example_inputs["ΔI_F"]
                text.insert(tk.END, f"ΔU_F = {r_D} Ω * {Delta_I_F} A\n")
            elif selected == "ΔI_F":
                text.insert(tk.END, "ΔI_F = ΔU_F / r_D\n")
                Delta_U_F = converted_example_inputs["ΔU_F"]
                r_D = converted_example_inputs["r_D"]
                text.insert(tk.END, f"ΔI_F = {Delta_U_F} V / {r_D} Ω\n")
        text.insert(tk.END, "\n")

        # Ergebnis
        text.insert(tk.END, "Ergebnis:\n")
        if formula == "R_F":
            if selected == "R_F":
                result = converted_example_inputs["U_F"] / converted_example_inputs["I_F"]
                result = self.convert_from_base_unit(result, self.unit_vars["R_F"].get(), "resistance")
            elif selected == "U_F":
                result = converted_example_inputs["R_F"] * converted_example_inputs["I_F"]
                result = self.convert_from_base_unit(result, self.unit_vars["U_F"].get(), "voltage")
            elif selected == "I_F":
                result = converted_example_inputs["U_F"] / converted_example_inputs["R_F"]
                result = self.convert_from_base_unit(result, self.unit_vars["I_F"].get(), "current")
        else:  # r_D
            if selected == "r_D":
                result = converted_example_inputs["ΔU_F"] / converted_example_inputs["ΔI_F"]
                result = self.convert_from_base_unit(result, self.unit_vars["r_D"].get(), "resistance")
            elif selected == "ΔU_F":
                result = converted_example_inputs["r_D"] * converted_example_inputs["ΔI_F"]
                result = self.convert_from_base_unit(result, self.unit_vars["ΔU_F"].get(), "voltage")
            elif selected == "ΔI_F":
                result = converted_example_inputs["ΔU_F"] / converted_example_inputs["r_D"]
                result = self.convert_from_base_unit(result, self.unit_vars["ΔI_F"].get(), "current")
        precision = 4
        rounded_result = round(float(result), precision)
        text.insert(tk.END, f"{selected} = {rounded_result} {self.get_unit(selected)}\n")

if __name__ == "__main__":
    root = tk.Tk()
    app = WiderstandsRechner(root)
    root.mainloop()