# Water-filling: phân bổ công suất cho các kênh song song

## Giới thiệu
Cho L kênh song song (L ≤ 10⁵) với độ lợi λᵢ > 0 và tổng công suất P, cần tìm xᵢ ≥ 0, Σxᵢ ≤ P
để cực đại tổng tốc độ C(x) = Σ log(1 + λᵢxᵢ).

Đây là bài toán lồi có nghiệm đóng (điều kiện KKT): xᵢ = max(μ − 1/λᵢ, 0), với mực nước μ thoả Σ xᵢ = P.
Dự án làm ba việc:
1. **Thuật toán chính xác O(L log L)**: sắp xếp 1/λᵢ rồi tính thẳng μ, không lặp, không siêu tham số.
2. **Đối chứng** bằng bisection và CVXPY (đúng đắn, tốc độ, độ bền số, chứng chỉ đối ngẫu).
3. **Thử vai trò của AI**: mạng neural (DeepSets) học theo ba chế độ unsupervised, supervised, hybrid.
   Kết luận: mạng không vượt được thuật toán chính xác; đầu ra dạng sparsemax (lớp water-filling) tốt hơn softmax rất nhiều.

Ví dụ: đầu vào `3 3` / `1 0.5 0.2` cho đầu ra `1.504077` / `2 1 0`.

## Các file

| File | Vai trò |
| --- | --- |
| `waterfill.py` | Chương trình chính. Đọc `input.txt`, ghi `output.txt` đúng định dạng đề. Chạy: `python3 waterfill.py [input] [output]`. Chỉ cần NumPy. |
| `waterfill_cvxpy_colab__done_.ipynb` | Notebook Colab: thuật toán chính xác, bisection, CVXPY; kiểm tra đúng đắn, đo thời gian theo L, ca biên, chứng chỉ đối ngẫu. Không cần GPU. |
| `waterfill_ai_colab__done2_.ipynb` | Notebook Colab: lớp water-filling khả vi, ScoreNet (softmax), LevelNet (dự đoán mực nước), LevelNet + Newton, và thí nghiệm end-to-end khi λ bị nhiễu. |
| `waterfill_ai_supervised_unsupervised_colab__Done_.ipynb` | Notebook Colab: 10 mô hình supervised / unsupervised / hybrid, ablation, kịch bản ngoài phân phối, thí nghiệm theo L đến 10⁵. |

Kèm theo: `bo_test_waterfill.zip` gồm 8 cặp `input_k.txt` / `output_k.txt` để kiểm tra `waterfill.py`.

## Cách dùng nhanh
- Chạy bài: tạo `input.txt` (dòng 1: `L P`; dòng 2: L số λ), chạy `python3 waterfill.py`, đọc `output.txt`
  (dòng 1: C với 6 chữ số thập phân; dòng 2: x₁ … x_L).
- Chạy notebook: mở trên Google Colab, chạy từ trên xuống. Notebook AI nên bật GPU (Runtime → Change runtime type).

## Lưu ý
Số liệu thời gian đo trên Colab; các mô hình AI chạy một seed. Chi tiết và phân tích nằm trong báo cáo.
