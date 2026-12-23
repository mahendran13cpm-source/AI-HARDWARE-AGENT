def diagnose_fault(fault):

    if fault == "Open Circuit":
        return "Possible wire disconnection"

    elif fault == "Possible Short Circuit":
        return "Possible short between circuit paths"

    elif fault == "Abnormal Voltage":
        return "Power supply problem"

    elif fault == "Circuit Normal":
        return "No fault detected"

    else:
        return "Unknown fault"


print(diagnose_fault("Open Circuit"))
