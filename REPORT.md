# Báo cáo dự đoán lượt thuê xe đạp theo giờ tại Seoul

Trên 648 giờ hệ thống hoạt động trong tháng 11/2018, Poisson GAM đạt MAE 180,60 lượt thuê/giờ, thấp hơn 14,0% so với baseline trung bình theo giờ. [Chỉ số test](results/test_metrics.csv)

## Dữ liệu và cách đánh giá

Nghiên cứu dùng bộ *Seoul Bike Sharing Demand* từ UCI Machine Learning Repository. Bộ dữ liệu gồm 8.760 bản ghi theo giờ về số lượt thuê xe tại Seoul, điều kiện thời tiết và thông tin ngày lễ [1].

Sau khi lọc các giờ hệ thống hoạt động và giữ cả giờ có 0 lượt thuê, train gồm 7.152 giờ từ tháng 12/2017 đến tháng 9/2018, validation gồm 665 giờ trong tháng 10/2018 và test gồm 648 giờ trong tháng 11/2018. Baseline lấy trung bình lượt thuê của từng giờ trong train. Poisson GAM được chọn trên validation rồi so sánh với baseline trên cùng tập test.

MAE và RMSE có đơn vị lượt thuê/giờ. R² so sánh sai số bình phương của mô hình với sai số khi dùng trung bình số lượt thuê thực tế trong tập test làm dự đoán.

## Mô hình và cấu hình spline

GAM biểu diễn ảnh hưởng của các biến bằng tổng các hàm thành phần. Các thành phần trơn trong nghiên cứu dùng P-spline, kết hợp cơ sở B-spline với mức phạt độ gồ ghề [2, 3].

**Các thành phần.** Spline bậc ba tuần hoàn trên miền [0, 24] nối đường theo giờ qua nửa đêm. Nhiệt độ, độ ẩm, tốc độ gió, lượng mưa, lượng tuyết và bức xạ mặt trời có spline riêng. Thứ trong tuần, mùa và ngày lễ là biến phân loại. Hai spline tương tác cho phép đường theo giờ đổi hình dạng vào cuối tuần và ngày lễ. Khi cả hai cờ bật, mô hình cộng cả hai thành phần tương tác [4].

**Giới hạn miền đầu vào.** Trước khi tính spline, giá trị thời tiết ngoài khoảng min–max của biến tương ứng trong train được đưa về biên gần nhất. Các giá trị cùng vượt một biên cho cùng dự đoán khi các biến còn lại giữ nguyên.

**Poisson GAM.** `PoissonGAM` trong `pyGAM` dùng phân phối Poisson và liên kết log [5]. Mô hình biểu diễn số lượt thuê kỳ vọng $\mu$ theo dạng $\log(\mu) = \beta_0 + \sum_j f_j(x_j)$. Mô hình khớp bằng bình phương tối thiểu có trọng số lặp, với cùng một hệ số phạt độ gồ ghề $\lambda$ cho các spline, kể cả spline tương tác. $\lambda$ càng lớn thì mức phạt càng mạnh. Biến phân loại dùng mức phạt mặc định của `pyGAM`. Trong mỗi cấu hình, chọn lượt thử đã hội tụ có MAE validation thấp nhất. Các lượt thử chưa hội tụ vẫn xuất hiện trong bảng để ghi lại toàn bộ lưới đã thử. [Các lượt thử Poisson](results/poisson_validation.csv)

**Chọn cấu hình.** Ít spline, E và Nhiều spline lần lượt dùng 8/6, 12/8 và 16/10 hàm cơ sở cho spline giờ và cho mỗi spline thời tiết. Cả ba dùng cùng biến đầu vào, bậc spline và tương tác. Lượt thử **Ít spline** với $\lambda = 10.000$ được chọn vì có MAE validation thấp nhất trong các lượt đã hội tụ, đạt 222,96 lượt/giờ. MAE tốt nhất của E và Nhiều spline lần lượt là 224,74 và 244,41 lượt/giờ. [Bảng so sánh cấu hình](results/validation_configurations.csv)

## Kết luận theo câu hỏi nghiên cứu

### RQ1 Nhu cầu theo giờ, mùa và thời tiết

Trong train, lượt thuê trung bình vào ngày thường (thứ Hai đến thứ Sáu) đạt đỉnh buổi sáng lúc 8 giờ và buổi chiều lúc 18 giờ. Cuối tuần đạt đỉnh lúc 17 giờ. Biểu đồ xếp các giờ ngày lễ vào hai nhóm này dựa trên thứ trong tuần. Mùa thu có lượt thuê trung bình cao nhất, với dữ liệu mùa thu trong train giới hạn ở tháng 9/2018.

Các giờ có mưa ghi nhận trung bình 172 lượt thuê, so với 744 ở các giờ khô ráo. Hệ số tương quan Pearson giữa nhiệt độ và lượt thuê là 0,59. Các trung bình này đồng thời phản ánh sự khác biệt về giờ, mùa và các điều kiện thời tiết đi kèm. [Biểu đồ khám phá dữ liệu](Gam_poisson.ipynb)

### RQ2 Hiệu quả dự đoán của Poisson GAM trên test

| Mô hình | MAE (lượt/giờ) | RMSE (lượt/giờ) | R² |
| --- | ---: | ---: | ---: |
| Baseline theo giờ | 209,99 | 307,74 | 0,544 |
| Poisson GAM | 180,60 | 295,57 | 0,579 |

So với baseline, Poisson GAM giảm MAE 29,39 lượt/giờ và RMSE 12,16 lượt/giờ, đồng thời tăng R² từ 0,544 lên 0,579. [Chỉ số test](results/test_metrics.csv) · [Dự đoán từng giờ](results/test_predictions.csv)

### RQ3 Thành phần mô hình và phân bố sai số

Các đường thành phần biểu diễn chênh lệch trên thang log của lượt thuê kỳ vọng. Chênh lệch $\Delta$ tương ứng với hệ số nhân $e^\Delta$ khi giữ các thành phần khác cố định. Thành phần thời tiết lấy trung vị của từng biến trong train làm mốc 0. Thành phần theo giờ lấy 12 giờ ngày thường không lễ làm mốc 0 và cộng spline tương tác cho cuối tuần hoặc ngày lễ. Hiệu ứng phân loại và hệ số chặn nằm ngoài đồ thị theo giờ.

Khi lượng mưa tăng từ 0 lên 1 mm và các biến khác giữ nguyên, thành phần mưa nhân dự đoán với khoảng 0,67. Các đường cong mô tả quan hệ mô hình học được từ dữ liệu quan sát. Mưa và tuyết ở mức cao có thể có ít quan sát hơn các mức gần 0. [Biểu đồ thành phần](Gam_poisson.ipynb)

Với Poisson GAM, MAE theo giờ cao nhất lúc 8 giờ, đạt 892,6 lượt/giờ trên 27 quan sát. MAE là 91,2 lượt/giờ trong 14 giờ mưa và 182,6 lượt/giờ trong 634 giờ khô ráo. Residual được tính bằng thực tế trừ dự đoán. Residual trung bình −30,3 lượt/giờ khi mưa tương ứng với dự đoán cao hơn thực tế trung bình 30,3 lượt/giờ. [Biểu đồ và bảng sai số theo nhóm](Gam_poisson.ipynb)

## Giới hạn

Tập test bao phủ một tháng mùa thu và chỉ có 14 giờ mưa, nên kết quả theo nhóm mưa dựa trên ít quan sát. Đánh giá dùng thời tiết quan sát cùng giờ. Khi dự báo trước, sai số của nguồn dự báo thời tiết có thể ảnh hưởng đến kết quả.

## References

1. Easwaramoorthy, S. (2020). *Seoul Bike Sharing Demand* [Bộ dữ liệu]. UCI Machine Learning Repository. [DOI 10.24432/C5F62R](https://doi.org/10.24432/C5F62R)
2. Hastie, T. và Tibshirani, R. (1986). Generalized Additive Models. *Statistical Science*, 1(3), 297–310. [DOI 10.1214/ss/1177013604](https://doi.org/10.1214/ss/1177013604)
3. Eilers, P. H. C. và Marx, B. D. (1996). Flexible Smoothing with B-splines and Penalties. *Statistical Science*, 11(2), 89–121. [DOI 10.1214/ss/1038425655](https://doi.org/10.1214/ss/1038425655)
4. pyGAM. *SplineTerm*. [Tài liệu về spline, chu kỳ và độ trơn](https://pygam.readthedocs.io/en/stable/reference/_autosummary/pygam.terms.SplineTerm.html)
5. pyGAM. *PoissonGAM*. [Tài liệu về mô hình Poisson và liên kết log](https://pygam.readthedocs.io/en/stable/reference/_autosummary/pygam.pygam.PoissonGAM.html)
