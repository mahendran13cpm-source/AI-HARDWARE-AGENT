def repair_advice(fault):

    if fault == "Open Circuit":
        return "Check wires and loose connections"

    elif fault == "Possible Short Circuit":
        return "Disconnect power and inspect short paths"

    elif fault == "Abnormal Voltage":
        return "Check power supply and voltage regulator"

    elif fault == "Circuit Normal":
        return "No repair required"

    else:
        return "Further testing required"


print(repair_advice("Open Circuit"))
