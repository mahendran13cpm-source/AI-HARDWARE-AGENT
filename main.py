def detect_fault(voltage, current):

    if voltage == 0 and current == 0:
        return "Open Circuit"

    elif voltage < 1 and current > 0.5:
        return "Possible Short Circuit"

    elif voltage < 4.5 or voltage > 5.5:
        return "Abnormal Voltage"

    else:
        return "Circuit Normal"


voltage = 5.0
current = 0.2

result = detect_fault(voltage, current)

print("AI HARDWARE AGENT")
print("Fault Status:", result)
