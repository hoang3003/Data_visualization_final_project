# Dự đoán lượt thuê xe đạp theo giờ tại Seoul

Dự án so sánh Poisson GAM với baseline trung bình theo giờ trên dữ liệu `SeoulBikeData.csv`. [Notebook thực nghiệm](Gam_poisson.ipynb) · [Báo cáo](REPORT.md)

## Cài đặt và chạy

Đặt `SeoulBikeData.csv` cùng thư mục với `Gam_poisson.ipynb` rồi mở terminal tại thư mục đó. Dùng môi trường Python 3.12.3 và cài các phiên bản đã dùng để tạo kết quả.

```shell
python -m pip install numpy==1.26.4 pandas==2.2.2 scipy==1.16.3 matplotlib==3.10.3 seaborn==0.13.2 scikit-learn==1.8.0 pygam==0.12.0 threadpoolctl==3.6.0 ipykernel==7.1.0
```

Trong VS Code, mở `Gam_poisson.ipynb`, chọn kernel của môi trường vừa cài rồi chọn **Run All**. Nếu kernel đã mở khi cài thư viện, hãy khởi động lại kernel trước khi chạy.

## Kết quả xuất ra

Khi chạy lại, notebook ghi đè bốn CSV trong `results/`.

- Các lượt thử và bảng chọn cấu hình. [Poisson GAM](results/poisson_validation.csv) · [So sánh cấu hình](results/validation_configurations.csv)
- Chỉ số tổng hợp và dự đoán từng giờ trên tập test. [Chỉ số test](results/test_metrics.csv) · [Dự đoán test](results/test_predictions.csv)
