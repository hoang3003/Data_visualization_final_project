# Dự đoán lượt thuê xe đạp theo giờ tại Seoul bằng Poisson GAM

Trên 1.270 giờ test, Poisson GAM đạt **MAE 138,81 lượt/giờ**, **RMSE 221,82 lượt/giờ** và **R² 0,883**. MAE thấp hơn **66,3%** so với baseline trung bình theo giờ. Kết quả đo khả năng dự đoán cho các giờ lấy mẫu ngẫu nhiên trong cùng giai đoạn quan sát. [Bảng kết quả test trong notebook](Gam_poisson.ipynb)

## Dữ liệu và thiết kế đánh giá

Bộ dữ liệu _Seoul Bike Sharing Demand_ gồm 8.760 bản ghi theo giờ từ ngày 01/12/2017 đến 30/11/2018. Mỗi bản ghi có số lượt thuê xe, thông tin lịch và điều kiện thời tiết. Sau khi loại giờ hệ thống ngừng hoạt động, còn 8.465 bản ghi. Các giờ hệ thống hoạt động có 0 lượt thuê vẫn được giữ. [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/560/seoul%2Bbike%2Bsharing%2Bdemand)

Các bản ghi ngày–giờ được xáo trộn với seed cố định `42` rồi chia theo tỷ lệ 70/15/15. Mỗi bản ghi thuộc đúng một tập.

| Split      | Target share | Hours | Purpose                                          |
| ---------- | -----------: | ----: | ------------------------------------------------ |
| Train      |          70% | 5,925 | Fit the model and calculate the hourly baseline  |
| Validation |          15% | 1,270 | Measure validation error for the fixed model     |
| Test       |          15% | 1,270 | Compare the fixed model with the hourly baseline |

## Mô hình và cấu hình cố định

Baseline dự đoán bằng lượt thuê trung bình của cùng giờ trong ngày trên tập train. Poisson GAM dùng phân phối Poisson và liên kết log để mô hình hóa số lượt thuê kỳ vọng. Trên thang log, dự đoán được tạo từ tổng hệ số chặn, các hiệu ứng phân loại và các thành phần spline. [Hastie và Tibshirani (1986)](https://doi.org/10.1214/ss/1177013604) · [Tài liệu PoissonGAM](https://pygam.readthedocs.io/en/stable/reference/_autosummary/pygam.pygam.PoissonGAM.html)

- **Giờ trong ngày** dùng spline tuần hoàn bậc ba với chu kỳ 24 giờ. Hai spline tương tác cho phép đường theo giờ thay đổi vào cuối tuần và ngày lễ. Khi cả hai điều kiện xảy ra, hai phần điều chỉnh được cộng lại.
- **Thứ trong tuần, mùa và ngày lễ** được đưa vào dưới dạng biến phân loại.
- **Thời tiết** gồm nhiệt độ, độ ẩm, tốc độ gió, lượng mưa, lượng tuyết và bức xạ mặt trời. Mỗi biến có một P-spline riêng. Khi dự đoán, spline ngoại suy nếu giá trị thời tiết nằm ngoài khoảng quan sát trên train. [Eilers và Marx (1996)](https://doi.org/10.1214/ss/1038425655) · [Tài liệu SplineTerm](https://pygam.readthedocs.io/en/stable/reference/_autosummary/pygam.terms.SplineTerm.html)

Notebook đặt cố định số hàm cơ sở và hệ số làm mượt của các spline trong mã. Poisson GAM được khớp một lần trên train. Sau khi kiểm tra hội tụ và xác nhận dự đoán validation là số hữu hạn, notebook tính MAE, RMSE và R² trên 1.270 giờ validation. [Bảng kết quả validation trong notebook](Gam_poisson.ipynb)

| Model       | Hour spline basis functions | Basis functions per weather spline |   λ | Validation MAE (rentals/hour) | Validation RMSE (rentals/hour) | Validation R² |
| ----------- | --------------------------: | ---------------------------------: | --: | ----------------------------: | -----------------------------: | ------------: |
| Poisson GAM |                          16 |                                 10 |  10 |                        134.13 |                         198.47 |         0.905 |

## Kết quả theo câu hỏi nghiên cứu

### RQ1. Nhu cầu thuê xe thay đổi thế nào theo giờ, mùa và thời tiết?

Trong tập train, lượt thuê trung bình ngày thường đạt đỉnh buổi sáng lúc **08:00** và buổi chiều lúc **18:00**. Cuối tuần đạt đỉnh lúc **18:00**. Mùa hè có lượt thuê trung bình cao nhất trong bốn mùa.

Các giờ mưa có trung bình **164 lượt thuê**, so với **764 lượt** ở các giờ không mưa. Tương quan Pearson giữa nhiệt độ và lượt thuê là **0,56**. Đây là các quan hệ quan sát được trong tập train, nơi giờ trong ngày, mùa và thời tiết cùng thay đổi. [Biểu đồ nhu cầu và tương quan](Gam_poisson.ipynb)

### RQ2. Poisson GAM dự đoán tốt đến đâu so với baseline?

Hai mô hình được đánh giá trên cùng 1.270 giờ test từ cả bốn mùa. MAE đo độ lệch tuyệt đối trung bình. RMSE nhạy hơn với các sai số lớn. R² so sánh tổng sai số bình phương với cách dự đoán bằng trung bình của biến đích trên tập test.

| Model           | MAE (rentals/hour) | RMSE (rentals/hour) |        R² |
| --------------- | -----------------: | ------------------: | --------: |
| Hourly baseline |             412.07 |              530.34 |     0.332 |
| **Poisson GAM** |         **138.81** |          **221.82** | **0.883** |

Poisson GAM giảm MAE **273,26 lượt/giờ** so với baseline. Biểu đồ **Actual vs. predicted rentals on the test set** vẽ dự đoán của hai mô hình cho từng bản ghi test. Điểm nằm phía trên đường chéo tương ứng với dự đoán cao hơn thực tế. [Biểu đồ và bảng chỉ số test trong notebook](Gam_poisson.ipynb)

### RQ3. Các thành phần GAM mô tả quan hệ gì và sai số tập trung ở đâu?

Biểu đồ **Actual vs. predicted hourly demand on the test set** đối chiếu hai đường trung bình theo giờ trên cùng 1.270 bản ghi test. Lúc **08:00**, mô hình dự đoán trung bình **861 lượt/giờ**, thấp hơn mức thực tế **1.017 lượt/giờ**. Lúc **18:00**, mô hình dự đoán trung bình **1.563 lượt/giờ**, cao hơn mức thực tế **1.524 lượt/giờ**. [Biểu đồ đối chiếu theo giờ](Gam_poisson.ipynb)

Các biểu đồ thành phần thời tiết lấy trung vị của từng biến trong train làm mốc và thể hiện độ chênh trên thang log của lượt thuê kỳ vọng. Ví dụ, khi lượng mưa tăng từ **0 lên 1 mm** và các đầu vào khác giữ nguyên, lượt thuê kỳ vọng theo mô hình còn khoảng **32%** so với mức dự đoán ở 0 mm. [Biểu đồ thành phần thời tiết](Gam_poisson.ipynb)

MAE theo giờ cao nhất lúc **08:00**, đạt **287,54 lượt/giờ** trên 53 quan sát. Trên các giờ mưa, GAM có MAE cao hơn và dự đoán dư trung bình **37,94 lượt/giờ**. Trong bảng, residual được tính bằng lượt thuê thực tế trừ lượt thuê dự đoán. [Biểu đồ và bảng sai số](Gam_poisson.ipynb)

| Rain condition | Test hours | Poisson GAM MAE (rentals/hour) | Mean residual (rentals/hour) |
| -------------- | ---------: | -----------------------------: | ---------------------------: |
| No rain        |      1,204 |                         137.04 |                         8.97 |
| Rain           |         66 |                         171.12 |                       −37.94 |

## Giới hạn

Các giờ lân cận có thể nằm ở cả train và test do cách lấy mẫu ngẫu nhiên. Vì vậy, phạm vi của kết quả là các giờ còn lại trong cùng giai đoạn quan sát. Đánh giá cũng dùng thời tiết quan sát tại giờ dự đoán. Khi dùng mô hình với dữ liệu thời tiết dự báo, sai số của đầu vào thời tiết có thể ảnh hưởng đến độ chính xác. Nhóm mưa chỉ có 66 giờ test, nên các chỉ số của nhóm này dựa trên ít quan sát hơn nhóm không mưa.
