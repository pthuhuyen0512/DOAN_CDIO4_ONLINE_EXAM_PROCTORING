from pathlib import Path
from ultralytics import YOLO

BASE_DIR = Path(__file__).resolve().parent.parent
WEIGHT_DIR = BASE_DIR / "CORE" / "weights"


def export_model(pt_name, onnx_name):
    pt_path = WEIGHT_DIR / pt_name
    print(f"\nExporting: {pt_path}")
    model = YOLO(str(pt_path))
    model.export(
        format="onnx",
        imgsz=640,
        dynamic=True,
        simplify=True,
    )
    generated = pt_path.with_suffix(".onnx")
    target = WEIGHT_DIR / onnx_name
    generated.rename(target)
    print(f"Saved: {target}")


if __name__ == "__main__":
    export_model(
        "calculator_detector.pt",
        "calculator_detector.onnx"
    )
    export_model(
        "behavior_detector.pt",
        "behavior_detector.onnx"
    )
    export_model(
        "yolo11s.pt",
        "yolo11s.onnx"
    )
    print("\nDONE")