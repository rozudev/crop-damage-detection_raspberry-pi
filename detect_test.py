import threading
import cv2
from ultralytics import YOLO

class ThreadedWebcam:
    def __init__(self, src=0):
        self.cap = cv2.VideoCapture(src, cv2.CAP_V4L2)

        # Force MJPEG compression to optimize USB 2.0 bandwidth
        self.cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc('M', 'J', 'P', 'G'))
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 800)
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
        self.cap.releas()

if __name__ == "__main__":
   # Start threaded video capture stream
   stream = ThreadedWebcam(0).start()

   # Load the exported NCNN YOLO11 model
   model = YOLO("yolo11n_ncnn_model", task="detect")

   print("Starting inference loop. Press 'q' to exit.")

   while True:
       ret, frame = stream.read()
       if not ret:
           print("Failed to grab frame from webcam.")
           break

       # Run NCNN inference
       results = model(frame, imgsz=640, verbose=False)
       annotated_frame = results[0].plot()

       #Display results in OpenCV window
       cv2.imshow("YOLO11n NCNN detection test", annotated_frame)
       if cv2.waitKey(1) & 0xFF == ord('q'):    
           break

   stream.stop()
   cv2.destroyAllWindows()

