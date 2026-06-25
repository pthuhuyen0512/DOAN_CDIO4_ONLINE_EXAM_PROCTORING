from ultralytics import YOLO

def main():
    model = YOLO("yolo11s.pt") 
    model.train(
        data="datasets/calculator_detection/data.yaml", 
        epochs=50,
        imgsz=640       
    )

if __name__ == "__main__":
    main()