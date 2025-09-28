# barcode_scanner.py
import cv2
from pyzbar.pyzbar import decode
import time

def scan_barcode():
    cap = cv2.VideoCapture(0)
    cap.set(3, 640)  # width
    cap.set(4, 480)  # height

    barcode_data = None

    while True:
        success, img = cap.read()
        for barcode in decode(img):
            barcode_data = barcode.data.decode('utf-8')
            print("Barcode Detected:", barcode_data)
            time.sleep(2)
            cap.release()
            cv2.destroyAllWindows()
            return barcode_data

        cv2.imshow("Scan Barcode", img)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    return None
