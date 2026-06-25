1. link git (gg driver --> file dàn ý)
2. Môi trường (python 3.11.9_venv)
    - pip file dlib-19.24.1-cp311-cp311-win_amd64.whl --> dlib cho python 3.11
    - chạy requiremets.txt

3. Dataset & Model & sơ đồ file(tạm thời)
    - datasets & training_results trong gg driver CDIO4
    - training.ipynb --> train bằng gpu
    - k cần thiết tải datasets & training/training_results và k chạy các file trong training vì đã dùng tạo model .pt sang .onnx --> bỏ trong CORE/weights 
    - sơ đồ file DOAN(tạm thời) & luồng chạy trong file .txt --> gg driver CDIO4 (v = đã hoàn thành)

4. Giao diện
    - giao diện cũ là bản 3.10 nên chưa bỏ vào
    - sắp xếp các file rõ ràng theo sơ đồ file(tạm thời) để clean code + dễ fix
    