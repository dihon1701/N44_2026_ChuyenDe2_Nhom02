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
| `waterfilling.py` | Chương trình chính. Đọc `input.txt`, ghi `output.txt` đúng định dạng đề. Chạy: `python3 waterfill.py [input] [output]`. Chỉ cần NumPy. |
| `Notebook1(CVXPY).ipynb` | Notebook Colab: thuật toán chính xác, bisection, CVXPY; kiểm tra đúng đắn, đo thời gian theo L, ca biên, chứng chỉ đối ngẫu. Không cần GPU. |
| `Notebook2(AI-Unsupervised).ipynb` | Notebook Colab: lớp water-filling khả vi, ScoreNet (softmax), LevelNet (dự đoán mực nước), LevelNet + Newton, và thí nghiệm end-to-end khi λ bị nhiễu. |
| `Notebook2(AI-supervised,unsupervised,hybrid).ipynb` | Notebook Colab: 10 mô hình supervised / unsupervised / hybrid, ablation, kịch bản ngoài phân phối, thí nghiệm theo L đến 10⁵. |

Kèm theo: `bo_test_waterfill.zip` gồm 8 cặp `input_k.txt` / `output_k.txt` để kiểm tra `waterfill.py`.

## Cách dùng nhanh
- Chạy bài: tạo `input.txt` (dòng 1: `L P`; dòng 2: L số λ), chạy `python3 waterfill.py`, đọc `output.txt`
  (dòng 1: C với 6 chữ số thập phân; dòng 2: x₁ … x_L).
- Chạy notebook: mở trên Google Colab, chạy từ trên xuống. Notebook AI nên bật GPU (Runtime → Change runtime type).

## Lưu ý
Dự án được xây dựng từ ý tưởng của bài báo "Practical Algorithms for a Family of Waterfilling Solutions" (D. P. Palomar và J. R. Fonollosa, IEEE Transactions on Signal Processing, 2005) về thuật toán water-filling chính xác, cùng bài toán water-filling trong Example 5.2 của sách Convex Optimization (S. Boyd và L. Vandenberghe). Phần thử nghiệm mạng neural tham khảo thêm kỹ thuật chiếu lên simplex của Duchi và cộng sự (2008), Condat (2016) và lớp sparsemax của Martins và Astudillo (2016).

## Tài liệu tham khảo 
[1] D. P. Palomar và J. R. Fonollosa, "Practical Algorithms for a Family of Waterfilling Solutions", IEEE Trans. Signal Processing, tập 53, số 2, tháng 2/2005, trang 686 đến 695 (tài liệu của đề tài): Proposition 1, Corollary 1, Algorithm 1 và 2, Mục V-A1.\
[2] S. Boyd và L. Vandenberghe, Convex Optimization, Mục 5.5, Example 5.2 (Water-filling), trang 245 đến 246 (tài liệu của đề tài).\
[3] L. Condat, Fast projection onto the simplex and the l1 ball, Mathematical Programming, 2016.\
[4] J. Duchi, S. Shalev-Shwartz, Y. Singer, T. Chandra, Efficient projections onto the l1-ball for learning in high dimensions, ICML 2008.\
[5] A. F. T. Martins, R. F. Astudillo, From Softmax to Sparsemax, ICML 2016.

