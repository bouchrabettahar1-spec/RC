
import tkinter as tk
from tkinter import ttk
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt


def fuzzy_system(inputs, antecedents, consequents, rules):
    ante_objects = {}
    cons_objects = {}
    
    for var, val in antecedents.items():
        u = np.arange(val['universe'][0], val['universe'][1]+1, val['universe'][2])
        ante_objects[var] = ctrl.Antecedent(u
        , var)
        for term, tri in val['terms'].items():
            ante_objects[var][term] = fuzz.trimf(u, tri)
    
    for var, val in consequents.items():
        u = np.arange(val['universe'][0], val['universe'][1]+1, val['universe'][2])
        cons_objects[var] = ctrl.Consequent(u, var)
        for term, tri in val['terms'].items():
            cons_objects[var][term] = fuzz.trimf(u, tri)
    
    rule_objects = []
    for r in rules:
        antecedent = None
        for var, term in r['if']:
            if antecedent is None:
                antecedent = ante_objects[var][term]
            else:
                antecedent = antecedent & ante_objects[var][term]
        consequent = cons_objects[r['then'][0]][r['then'][1]]
        rule_objects.append(ctrl.Rule(antecedent, consequent))
    
    ctrl_system = ctrl.ControlSystem(rule_objects)
    sim = ctrl.ControlSystemSimulation(ctrl_system)
    
    for var, val in inputs.items():
        sim.input[var] = val
    
    sim.compute()
    results = {var: sim.output[var] for var in sim.output}
    return results, ante_objects, cons_objects

# --- بيانات تمرين 1 ---
inputs = {'temperature': 28, 'humidity': 65}
antecedents = {
    'temperature': {'universe': [0, 45, 1], 'terms': {'cold':[0,15,25], 'pleasant':[15,22,30], 'hot':[25,35,45]}},
    'humidity': {'universe':[0,100,1], 'terms': {'dry':[0,25,50], 'normal':[30,50,70], 'humid':[60,80,100]}}
}
consequents = {
    'speed': {'universe':[0,100,1], 'terms': {'low':[0,25,50], 'medium':[30,50,70], 'high':[60,80,100]}}
}
rules = [
    {'if':[('temperature','cold')], 'then':('speed','low')},
    {'if':[('temperature','pleasant')], 'then':('speed','medium')},
    {'if':[('temperature','hot')], 'then':('speed','high')},
    {'if':[('humidity','humid')], 'then':('speed','high')},
    {'if':[('humidity','dry')], 'then':('speed','low')},
    {'if':[('humidity','normal')], 'then':('speed','medium')}
]

# --- إنشاء واجهة Tkinter ---
def run_fuzzy():
    # قراءة القيم من الواجهة
    temp_val = float(temp_entry.get())
    hum_val = float(hum_entry.get())
    inputs_gui = {'temperature': temp_val, 'humidity': hum_val}
    
    # حساب النتيجة
    result, ante_objs, cons_objs = fuzzy_system(inputs_gui, antecedents, consequents, rules)
    result_label.config(text=f"Vitesse calculée: {result['speed']:.2f}%")
    
    # رسم الدوال الثلاثية
    plt.figure(figsize=(10,6))
    
    # رسم الحرارة
    plt.subplot(3,1,1)
    for term in ante_objs['temperature'].terms:
        plt.plot(ante_objs['temperature'].universe, 
                 fuzz.trimf(ante_objs['temperature'].universe, antecedents['temperature']['terms'][term]), label=term)
    plt.axvline(temp_val, color='r', linestyle='--', label='Input Temp')
    plt.title("Temperature")
    plt.legend()
    
    # رسم الرطوبة
    plt.subplot(3,1,2)
    for term in ante_objs['humidity'].terms:
        plt.plot(ante_objs['humidity'].universe, 
                 fuzz.trimf(ante_objs['humidity'].universe, antecedents['humidity']['terms'][term]), label=term)
    plt.axvline(hum_val, color='r', linestyle='--', label='Input Humidity')
    plt.title("Humidity")
    plt.legend()
    
    # رسم السرعة
    plt.subplot(3,1,3)
    for term in cons_objs['speed'].terms:
        plt.plot(cons_objs['speed'].universe, 
                 fuzz.trimf(cons_objs['speed'].universe, consequents['speed']['terms'][term]), label=term)
    plt.axhline(result['speed'], color='r', linestyle='--', label='Output Speed')
    plt.title("Speed")
    plt.legend()
    
    plt.tight_layout()
    plt.show()


root = tk.Tk()
root.title("Fuzzy Logic - Exercice 1")
tk.Label(root, text="Température (°C):").grid(row=0, column=0)
temp_entry = tk.Entry(root)
temp_entry.grid(row=0, column=1)
temp_entry.insert(0, "28")

tk.Label(root, text="Humidité (%):").grid(row=1, column=0)
hum_entry = tk.Entry(root)
hum_entry.grid(row=1, column=1)
hum_entry.insert(0, "65")

calc_btn = tk.Button(root, text="Calculer Vitesse", command=run_fuzzy)
calc_btn.grid(row=2, column=0, columnspan=2, pady=10)

result_label = tk.Label(root, text="Vitesse calculée: ")
result_label.grid(row=3, column=0, columnspan=2)

root.mainloop()