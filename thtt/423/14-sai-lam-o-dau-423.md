---
layout: thtt_article
title: "Sai lầm ở đâu?: Lời giải một bài toán hình học không gian & Giải đáp bài: Tình huống và xử lí"
slug: "14-sai-lam-o-dau-423"
section: "Sai lầm ở đâu?"
author: "Thân Văn Dự (GV THPT Lạng Giang Số 1, Bắc Giang) & Hồng Quang"
issue: 423
month: "09"
year: 2012
magazine_pages: "31"
pages: "31"
lang: vi
permalink: /thtt/423/14-sai-lam-o-dau-423/
---

## Lời giải một bài toán hình học không gian

*Thân Văn Dự (GV THPT Lạng Giang Số 1, Bắc Giang)*

Trong giờ bài tập toán, thầy giáo giao cho cả lớp làm một bài tập hình học:

> *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, $SA = a\sqrt{2}$, $SA$ vuông góc với mặt phẳng đáy. Gọi $M$ là một điểm chuyển động trên đoạn thẳng $SC$. Xác định vị trí $M$ để diện tích tam giác $MBD$ là nhỏ nhất.*

Sau 15 phút, bạn Nam đã lên bảng trình bày lời giải bài toán đó như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/423/figures/fig-16-sai-lam-hinh-chop.svg' | relative_url }}" alt="Hình chóp S.ABCD trong mục Sai lầm ở đâu">
  <figcaption>Hình chóp $S.ABCD$</figcaption>
</figure>

**Lời giải của bạn Nam.** Gọi $O = AC \cap BD$. Ta có $BD \perp AC$ và $SA \perp BD$ nên $BD \perp (SAC)$. Mà $MO \subset (SAC)$ nên $BD \perp MO$ tại $O$. Suy ra $MO$ là đường cao của tam giác $MBD$.

Do $S_{MBD} = \dfrac{1}{2}BD \cdot MO$ nên $S_{MBD}$ nhỏ nhất khi và chỉ khi $MO$ nhỏ nhất $\Leftrightarrow MO \perp (ABCD) \Leftrightarrow MO \parallel SA$.

Xét tam giác $SAC$ có $O$ là trung điểm của $AC$, $MO \parallel SA$, suy ra $M$ là trung điểm của đoạn $SC$.

Vậy diện tích tam giác $MBD$ là nhỏ nhất khi $M$ là trung điểm của $SC$.

*Theo bạn lời giải của bạn Nam đã chính xác chưa? Và lời giải của bạn như thế nào?*

---

## Giải đáp bài: Tình huống và xử lí

*(Đề đăng trên THTT số 420, tháng 6 năm 2012 — Hồng Quang)*

Nhận xét rằng, lời giải của ba trong bốn nhóm học sinh đã đề xuất xét thiếu trường hợp. Rõ ràng nếu hàm số đã cho có cực đại, cực tiểu đồng thời $y_{\text{CĐ}} \cdot y_{\text{CT}} > 0$ thì đồ thị của hàm số cũng chỉ cắt trục hoành tại một điểm. Ta có thể giải lại bài toán này như sau:

Đồ thị hàm số $y = x^3 + mx + 2$ cắt trục hoành tại một điểm trong các trường hợp:

- **Trường hợp 1.** Phương trình $y' = 3x^2 + m = 0 \; (*)$ có một nghiệm kép hoặc vô nghiệm. Điều này tương đương với
  $$-\frac{m}{3} \le 0 \Leftrightarrow m \ge 0. \tag{1}$$
- **Trường hợp 2.** Hàm số $y = x^3 + mx + 2$ có cực đại, cực tiểu và $y_{\text{CĐ}} \cdot y_{\text{CT}} > 0$. Hàm số có cực đại, cực tiểu khi phương trình $(*)$ có hai nghiệm phân biệt, tức là
  $$m < 0. \tag{2}$$
  Lúc này phương trình $(*)$ có hai nghiệm $x_1 = \sqrt{-\dfrac{m}{3}}$ và $x_2 = -\sqrt{-\dfrac{m}{3}}$. Ta có
  $$y_{\text{CĐ}} \cdot y_{\text{CT}} = \left(2 + \frac{2m}{3}\sqrt{-\frac{m}{3}}\right)\left(2 - \frac{2m}{3}\sqrt{-\frac{m}{3}}\right) > 0 \Leftrightarrow 4 + \frac{4m^3}{27} > 0 \Leftrightarrow m > -3. \tag{3}$$
  Từ (2) và (3) dẫn đến $-3 < m < 0$.

**Kết luận:** Với $m > -3$ thì đồ thị hàm số đã cho chỉ cắt trục hoành tại một điểm.

*Nhận xét:* Tòa soạn tuyên dương 5 bạn học sinh có lời bình tốt, gửi bài sớm đến từ Hà Nội, Vĩnh Phúc, Hà Nam, Thanh Hóa và Thái Bình.
