import threading
import cv2
from ultralytics import YOLO

class ThreadedWebcam:
    def __init__(self, src=0):
        self.cap = cv2.VideoCapture(src, cv2.CAP_V4L2)

        self.cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc('M', 'J', 'P', 'G'))
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        self.cap.set(cv2.CAP_PROP_FPS, 30)
        self.ret, self.frame = self.cap.read()
        self.stopped = False
        self.lock = threading.Lock()

    def start(self):
        threading.Thread(target=self.update, daemon=True).start()
        return self

    def update(self):
        while not self.stopped:
            ret, frame = self.cap.read()
            if ret:
                with self.lock:
                    self.ret, self.frame = ret, frame


    def read(self):
        with self.lock:
            return self.ret, self.frame.copy()

    def stop(self):
        self.stopped = True
        self.cap.release()

if __name__ == "__main__":
    stream = ThreadedWebcam(0).start()

    model = YOLO("final_ncnn_model", task="detect")
    print("Starting crop damage detection final system.")

    while True:
        ret, frame = stream.read()
        if not ret:
            print("Failed to grab frame from webcam.")
            break

        results = model(frame, imgsz=640, conf=0.4, verbose=False)
        annotated_frame = results[0].plot()

        cv2.imshow("FRONTIER - Crop damage detection eggplant Final System", annotated_frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    stream.stop()
    cv2.destroyAllWindows()

