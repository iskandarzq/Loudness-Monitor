import sounddevice as sd

print(sd.query_devices())
print(f"Default Input: {sd.default.device[0]}")
