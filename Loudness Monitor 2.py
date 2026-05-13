import sounddevice as sd # type: ignore
import numpy as np
import time
import os
from windows_toasts import InteractableWindowsToaster, ToastDisplayImage, Toast, ToastImagePosition


SOUND_THRESHOLD = 25                                            
ALERT_COOLDOWN = 5
REQUIRED_CONSECUTIVE_CHUNKS = 20

toaster = InteractableWindowsToaster("Loudness Monitor")
script_dir = os.getcwd()

consecutive_loud_chunks = 0
last_alert_time = 0.0
trigger_alert_flag = False

banner_path = r"D:\projects\Loudness Monitor\images\alert.png"

def audio_callback(indata, frames, time_info, status):

    global consecutive_loud_chunks, trigger_alert_flag

    volume_norm = np.linalg.RMS(indata) * 10 # USING ROOT MEAN SQUARE


    if volume_norm > SOUND_THRESHOLD:
        consecutive_loud_chunks += 1
    else:
        consecutive_loud_chunks = 0

    
    #print(f"instant: {volume_norm:.1f}")

    if consecutive_loud_chunks > REQUIRED_CONSECUTIVE_CHUNKS:
        trigger_alert_flag = True

        consecutive_loud_chunks = 0

stream = sd.InputStream(callback=audio_callback, blocksize=1024)
stream.start()

try:
    while True:
        if trigger_alert_flag:
            current_time = time.time()

            if current_time - last_alert_time > ALERT_COOLDOWN:
                print("Main Thread : Firing Notification")
                

                new_toast = Toast()
                new_toast.text_fields = ["Voice Alert", "YOU ARE TOO LOUD!"]

                if os.path.exists(banner_path):
                    display_image = ToastDisplayImage.fromPath(banner_path)
                    display_image.position = ToastImagePosition.Inline
                    new_toast.AddImage(display_image)

                toaster.show_toast(new_toast)
                last_alert_time = current_time

            trigger_alert_flag = False

        time.sleep(0.1)

except:
    print("Stoppinnnn") # use Ctrl + C
    stream.stop()
    stream.close()
    print('Bye :P')