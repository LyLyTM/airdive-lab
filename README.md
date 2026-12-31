# airdive-lab

Kiểm toán số học chính xác (phân số `Fraction`) đối với abstract của
Ziying Song và cộng sự, *AirDive: Selective Corrections for Frozen
Robot Policies*, [arXiv:2612.47757](https://arxiv.org/abs/2612.47757)
(nộp 30/12/2026). Chỉ đọc abstract chính thức; lab này không chạy
policy robot gốc. Thư viện chuẩn thuần, không phụ thuộc ngoài.

## Abstract nói gì

- AirDive là giao thức không huấn luyện: chạy mỗi policy có/không có
  correction (góc nhìn thứ hai hoặc vươn về mục tiêu) từ cùng điểm
  bắt đầu, xếp hạng task theo rescues trừ disruptions, rồi chấm mỗi
  policy theo danh sách của chính nó, của đối thủ và danh sách chung.
- Trên LIBERO-PRO, giúp π₀.₅ ở 7/27 task nâng success 57,8% → 78,2%,
  cao hơn 71,4% khi giúp cả 27 task.
- Lợi thế trước OpenVLA-OFT là 23,5 điểm khi cả hai dùng danh sách
  của OpenVLA-OFT và 51,2 điểm khi cả hai dùng danh sách của π₀.₅.
  Độ dịch này lặp lại từ điểm bắt đầu chung với seed mới.
- Trên 20 task mới, hoán đổi danh sách cùng độ dài làm biên độ dịch
  trung bình 8,65 điểm. Chuyển động cũng quan trọng: về nhà thắng
  vươn về mục tiêu ở một số task, thua ở task khác.

Abstract không in: số episode/seed, CI, success từng task, success
tuyệt đối của OpenVLA-OFT dưới danh sách của nó/danh sách chung, độ
dài danh sách của OpenVLA-OFT và trên 20 task mới, việc xếp hạng
task có tách khỏi tập episode được chấm hay không, chi phí/thời
gian correction, số task mỗi loại chuyển động thắng.

## Phát hiện của lab

1. **7 task được giúp phải tăng trung bình +78,7 điểm mỗi task**
   (trọng số task bằng nhau): mức tăng trung bình 20,4 điểm trên 27
   task dồn hết vào 7 task, tức các task đó đi từ gần thất bại hoàn
   toàn tới gần thành công hoàn toàn. Hệ quả kéo theo: 20 task còn
   lại, khi được giúp, giảm trung bình −9,18 điểm mỗi task — đó là
   cái giá phá vỡ (disruption) hàm ý bởi chính hai con số 78,2 và
   71,4, với giả định hai lần chạy dùng chung episode/điểm bắt đầu.
2. **Danh sách task quyết định kết luận so sánh**: biên độ trước
   OpenVLA-OFT dịch 27,7 điểm (gấp 2,18 lần) chỉ vì đổi danh sách.
   Dưới danh sách của π₀.₅, OpenVLA-OFT bị ghim ở đúng 27,0%
   (78,2 − 51,2); success của π₀.₅ dưới danh sách đối thủ và kết quả
   danh sách chung không được in, nên một nửa bảng so sánh còn thiếu.
3. **Hoán đổi danh sách trên 20 task mới dịch biên 8,65 điểm** —
   bằng 31% độ dịch 27,7 điểm ở trên, nhưng abstract không cho độ
   lệch chuẩn/CI/số episode, và không nói 8,65 là trung bình có dấu
   hay trị tuyệt đối; độ dài danh sách hoán đổi cũng không in.
4. **Không gian chọn 7/27 là 888.030 danh sách**: xếp hạng theo
   rescues−disruptions rồi chấm trên cùng episode sẽ là chọn lọc
   trong mẫu (winner's curse). Abstract nói độ dịch biên lặp lại với
   seed mới, nhưng không nói rõ mức tăng 57,8→78,2 có được đo trên
   episode tách khỏi bước xếp hạng hay không.
5. **Mẫu số không suy ngược duy nhất được**: 57,8/78,2/71,4% (làm
   tròn 1 chữ số thập phân) khớp với N=147 episode (85/115/105) và
   với 18 episode/task, N=486 (281/380/347), cùng nhiều N lớn hơn.
   Không có số episode nên không gắn được CI; minh họa Wilson
   không cặp: N=540 cho base [53,6; 61,9] và selective [74,5; 81,5]
   — thiết kế cùng điểm bắt đầu (cặp) sẽ hẹp hơn, nhưng abstract
   không in khoảng nào.
6. **"Một số task" thắng/thua theo loại chuyển động không có số
   đếm**: về nhà vs vươn về mục tiêu có thể là 1–26 task mỗi phía
   trong 27; không phân bổ thì không biết correction nào nên mặc
   định.

## Chạy

```bash
python3 benchmark.py          # 6 bảng kiểm toán
python3 -m unittest -v        # 12 test
```

## English summary

Exact-arithmetic (`Fraction`) audit of the AirDive abstract
(arXiv:2612.47757). Helping 7/27 LIBERO-PRO tasks lifts π₀.₅ from
57.8% to 78.2% vs 71.4% helping all; equal task weighting implies
the 7 helped tasks gain +78.7 points each on average and the other
20 lose −9.18 points each when helped. The lead over OpenVLA-OFT
swings 27.7 points (23.5 vs 51.2) purely with whose task list is
used, pinning OpenVLA-OFT at 27.0% under π₀.₅'s list. Episode
counts, CIs, per-task tables and the ranking/scoring split are not
in the abstract. Standard library only.
