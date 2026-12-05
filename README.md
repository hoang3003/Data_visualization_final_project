# Dự đoán lượt thuê xe đạp theo giờ tại Seoul

Dự án dùng **Poisson GAM** để dự đoán số lượt thuê xe trong một giờ dựa trên lịch và thời tiết. Trên 1.270 giờ test, mô hình đạt **MAE 138,81 lượt/giờ**, thấp hơn **66,3%** so với baseline dự đoán bằng lượt thuê trung bình của cùng giờ trên tập train. [Notebook](Gam_poisson.ipynb) · [Báo cáo](REPORT.md)

## Dữ liệu và cách đánh giá

Notebook giữ 8.465 giờ hệ thống hoạt động, kể cả các giờ có 0 lượt thuê. Dữ liệu được chia ngẫu nhiên theo từng bản ghi ngày–giờ với tỷ lệ **70/15/15** và seed **`42`**, cho 5.925 giờ train, 1.270 giờ validation và 1.270 giờ test. Notebook khớp Poisson GAM một lần trên train với cấu hình cố định gồm **16** hàm cơ sở cho spline giờ, **10** cho mỗi spline thời tiết và **λ = 10**. Sau đó, notebook tính sai số trên validation và test. [Dữ liệu Seoul Bike Sharing Demand](https://archive.ics.uci.edu/dataset/560/seoul%2Bbike%2Bsharing%2Bdemand)

## Chạy notebook

1. Mở terminal tại thư mục dự án. Dùng Python **3.12.3** và kiểm tra `SeoulBikeData.csv` nằm cùng thư mục với `Gam_poisson.ipynb`.
2. Cài các phiên bản thư viện đã dùng để tạo kết quả.

   ```shell
   python -m pip install numpy==1.26.4 pandas==2.2.2 scipy==1.16.3 matplotlib==3.10.3 seaborn==0.13.2 scikit-learn==1.8.0 pygam==0.12.0 threadpoolctl==3.6.0 ipykernel==7.1.0
   ```

3. Mở notebook trong VS Code, chọn kernel của môi trường vừa cài rồi chọn **Run All**. Nếu kernel đã mở trước khi cài thư viện, hãy khởi động lại kernel.

## Kết quả trong notebook

- **RQ1** mô tả nhu cầu trên tập train theo giờ, ngày thường và cuối tuần, mùa và điều kiện thời tiết.
- **RQ2** so sánh Poisson GAM với baseline trên cùng tập test bằng MAE, RMSE, R² và biểu đồ thực tế so với dự đoán.
- **RQ3** đối chiếu lượt thuê trung bình thực tế và dự đoán theo giờ trên cùng các bản ghi test, vẽ các thành phần thời tiết và phân tích sai số theo giờ và tình trạng mưa.
