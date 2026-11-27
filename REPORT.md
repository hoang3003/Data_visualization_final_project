# Báo cáo dự đoán lượt thuê xe đạp theo giờ tại Seoul

Trên 648 giờ hệ thống hoạt động trong tháng 11/2018, Poisson GAM đạt MAE 168,85 lượt thuê/giờ, thấp hơn 19,6% so với baseline trung bình theo giờ.

## Dữ liệu và cách đánh giá

Nghiên cứu dùng bộ *Seoul Bike Sharing Demand* từ UCI Machine Learning Repository. Bộ dữ liệu gồm 8.760 bản ghi theo giờ về số lượt thuê xe tại Seoul, điều kiện thời tiết và thông tin ngày lễ [1].

Sau khi lọc các giờ hệ thống hoạt động và giữ cả giờ có 0 lượt thuê, train gồm 7.152 giờ từ tháng 12/2017 đến tháng 9/2018, validation gồm 665 giờ trong tháng 10/2018 và test gồm 648 giờ trong tháng 11/2018. Baseline lấy trung bình lượt thuê của từng giờ trong train. Poisson GAM được huấn luyện trên train với một cấu hình cố định. Tập validation dùng để đo sai số trước khi so sánh với baseline trên tập test.

MAE và RMSE có đơn vị lượt thuê/giờ. R² so sánh sai số bình phương của mô hình với sai số khi dùng trung bình số lượt thuê thực tế trong tập test làm dự đoán.

## Mô hình và cấu hình spline

GAM biểu diễn ảnh hưởng của các biến bằng tổng các hàm thành phần. Các thành phần trơn trong nghiên cứu dùng P-spline, kết hợp cơ sở B-spline với mức phạt độ gồ ghề [2, 3].

**Các thành phần.** Giờ, thứ trong tuần, mùa và ngày lễ là các biến phân loại, giống như trong GLM. Nhiệt độ, độ ẩm, tốc độ gió, lượng mưa, lượng tuyết và bức xạ mặt trời có spline riêng [4]. GAM cộng các thành phần trên thang log.

**Giới hạn miền đầu vào.** Trước khi tính spline, giá trị thời tiết ngoài khoảng min–max của biến tương ứng trong train được đưa về biên gần nhất. Các giá trị cùng vượt một biên cho cùng dự đoán khi các biến còn lại giữ nguyên.

**Poisson GAM.** `PoissonGAM` trong `pyGAM` dùng phân phối Poisson và liên kết log [5]. Mô hình biểu diễn số lượt thuê kỳ vọng $\mu$ theo dạng $\log(\mu) = \beta_0 + \sum_j f_j(x_j)$. Mô hình dùng 6 hàm cơ sở cho mỗi spline thời tiết và mức phạt cố định $\lambda = 10.000$, lấy từ cấu hình GAM trước đó. Biến phân loại dùng mức phạt mặc định của `pyGAM`.

**Validation.** Mô hình hội tụ sau khi fit trên train và đạt MAE 207,46 lượt/giờ trên validation.

## Kết luận theo câu hỏi nghiên cứu

### RQ1 Nhu cầu theo giờ, mùa và thời tiết

Trong train, lượt thuê trung bình vào ngày thường (thứ Hai đến thứ Sáu) đạt đỉnh buổi sáng lúc 8 giờ và buổi chiều lúc 18 giờ. Cuối tuần đạt đỉnh lúc 17 giờ. Biểu đồ xếp các giờ ngày lễ vào hai nhóm này dựa trên thứ trong tuần. Mùa thu có lượt thuê trung bình cao nhất, với dữ liệu mùa thu trong train giới hạn ở tháng 9/2018.

Các giờ có mưa ghi nhận trung bình 172 lượt thuê, so với 744 ở các giờ khô ráo. Hệ số tương quan Pearson giữa nhiệt độ và lượt thuê là 0,59. Các trung bình này đồng thời phản ánh sự khác biệt về giờ, mùa và các điều kiện thời tiết đi kèm. [Biểu đồ khám phá dữ liệu](Gam_poisson.ipynb)

### RQ2 Hiệu quả dự đoán của Poisson GAM trên test

| Mô hình | MAE (lượt/giờ) | RMSE (lượt/giờ) | R² |
| --- | ---: | ---: | ---: |
| Baseline theo giờ | 209,99 | 307,74 | 0,544 |
| Poisson GAM | 168,85 | 260,84 | 0,672 |

So với baseline, Poisson GAM giảm MAE 41,14 lượt/giờ và RMSE 46,90 lượt/giờ. Trên cùng tập test, MAE giảm từ 180,60 ở cấu hình GAM trước đó xuống 168,85 lượt/giờ.

### RQ3 Thành phần mô hình và phân bố sai số

Các đường thành phần biểu diễn chênh lệch trên thang log của lượt thuê kỳ vọng. Chênh lệch $\Delta$ tương ứng với hệ số nhân $e^\Delta$ khi giữ các thành phần khác cố định. Thành phần thời tiết lấy trung vị của từng biến trong train làm mốc 0. Biểu đồ theo giờ hiển thị hiệu ứng riêng của từng giờ với 12 giờ làm mốc 0. Các hiệu ứng thứ trong tuần, mùa, ngày lễ và hệ số chặn nằm ngoài biểu đồ này.

Khi lượng mưa tăng từ 0 lên 1 mm và các biến khác giữ nguyên, thành phần mưa nhân dự đoán với khoảng 0,66. Các đường cong mô tả quan hệ mô hình học được từ dữ liệu quan sát. Mưa và tuyết ở mức cao có thể có ít quan sát hơn các mức gần 0. [Biểu đồ thành phần](Gam_poisson.ipynb)

Với Poisson GAM, MAE theo giờ cao nhất lúc 8 giờ, đạt 742,5 lượt/giờ trên 27 quan sát. MAE là 90,6 lượt/giờ trong 14 giờ mưa và 170,6 lượt/giờ trong 634 giờ khô ráo. Residual được tính bằng thực tế trừ dự đoán. Residual trung bình −15,4 lượt/giờ khi mưa tương ứng với dự đoán cao hơn thực tế trung bình 15,4 lượt/giờ. [Biểu đồ và bảng sai số theo nhóm](Gam_poisson.ipynb)

## So sánh Poisson GLM

GLM dự đoán số lượt thuê xe theo giờ bằng `PoissonRegressor` của scikit-learn với liên kết log. Sáu biến thời tiết được chuẩn hóa. Giờ, thứ trong tuần, mùa và ngày lễ được mã hóa one-hot. Các bước tiền xử lý và mô hình được khớp trên cùng 7.152 bản ghi huấn luyện của GAM. Với `alpha=1` mặc định và `max_iter=1000`, GLM hội tụ sau 125 vòng lặp và cho giá trị dự đoán hữu hạn trên cả 648 bản ghi kiểm tra. [Cấu hình và kết quả trong notebook](Gam_poisson.ipynb#so-sánh-poisson-glm)

| Mô hình | MAE (lượt/giờ) | RMSE (lượt/giờ) | R² |
| --- | ---: | ---: | ---: |
| Baseline theo giờ | 209,99 | 307,74 | 0,544 |
| Poisson GLM | 187,63 | 261,52 | 0,670 |
| Poisson GAM | 168,85 | 260,84 | 0,672 |

Trên tập kiểm tra, GAM có MAE và RMSE thấp nhất, đồng thời có R² cao nhất. Hai mô hình dùng cùng các biến lịch dưới dạng phân loại. GLM dùng các thành phần thời tiết tuyến tính trên thang log, còn GAM dùng các hàm trơn. Hai mô hình cũng khác nhau về cách tiền xử lý thời tiết và mức phạt.

## Giới hạn

Tập test bao phủ một tháng mùa thu và chỉ có 14 giờ mưa, nên kết quả theo nhóm mưa dựa trên ít quan sát. Đánh giá dùng thời tiết quan sát cùng giờ. Khi dự báo trước, sai số của nguồn dự báo thời tiết có thể ảnh hưởng đến kết quả.

## References

1. Easwaramoorthy, S. (2020). *Seoul Bike Sharing Demand* [Bộ dữ liệu]. UCI Machine Learning Repository. [DOI 10.24432/C5F62R](https://doi.org/10.24432/C5F62R)
2. Hastie, T. và Tibshirani, R. (1986). Generalized Additive Models. *Statistical Science*, 1(3), 297–310. [DOI 10.1214/ss/1177013604](https://doi.org/10.1214/ss/1177013604)
3. Eilers, P. H. C. và Marx, B. D. (1996). Flexible Smoothing with B-splines and Penalties. *Statistical Science*, 11(2), 89–121. [DOI 10.1214/ss/1038425655](https://doi.org/10.1214/ss/1038425655)
4. pyGAM. *SplineTerm*. [Tài liệu về spline, chu kỳ và độ trơn](https://pygam.readthedocs.io/en/stable/reference/_autosummary/pygam.terms.SplineTerm.html)
5. pyGAM. *PoissonGAM*. [Tài liệu về mô hình Poisson và liên kết log](https://pygam.readthedocs.io/en/stable/reference/_autosummary/pygam.pygam.PoissonGAM.html)
