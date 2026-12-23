from diagnosis import diagnose_fault
from repair_advisor import repair_advice


def detect_fault(voltage, current):

    if voltage == 0 and current == 0:
        return "Open Circuit"

    elif voltage < 1 and current > 0.5:
        return "Possible Short Circuit"

    elif voltage < 4.5 or voltage > 5.5:
        return "Abnormal Voltage"

    else:
        return "Circuit Normal"


def hardware_agent(voltage, current):

    fault = detect_fault(voltage, current)

    diagnosis = diagnose_fault(fault)

    advice = repair_advice(fault)

    print("\n===== AI HARDWARE AGENT =====")
    print("Voltage:", voltage, "V")
    print("Current:", current, "A")
    print("Detected Fault:", fault)
    print("Diagnosis:", diagnosis)
    print("Repair Advice:", advice)


# Test
hardware_agent(3.2, 0.2)
