---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp «Tính thể tích» (Số 473) & Đáp án nào?"
slug: 14-sai-lam-o-dau-dap-an-nao
section: "Sai lầm ở đâu?"
author: "Kihivi & Đặng Quỳnh Hoa (GV THPT Nghèn, H. Can Lộc, Hà Tĩnh)"
issue: 477
month: "03"
year: 2017
magazine_pages: "39"
pages: [41]
lang: vi
permalink: /thtt/477/14-sai-lam-o-dau-dap-an-nao/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/477/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Tính thể tích
*(Đề đăng trên TH&TT số 473, tháng 11 năm 2016 — Kihivi)*

**Phân tích.** Công thức tỉ số thể tích
$$\frac{V_{S.BCNM}}{V_{S.ABCD}} = \frac{SM}{SA} \cdot \frac{SB}{SB} \cdot \frac{SC}{SC} \cdot \frac{SN}{SD}$$
là **không đúng**. Ta chỉ có kết quả trong trường hợp hình chóp tam giác $S.ABC$ với $A', B', C'$ lần lượt thuộc các đường thẳng $SA, SB, SC$ ($A', B', C'$ khác $A, B, C$):
$$\frac{V_{S.A'B'C'}}{V_{S.ABC}} = \frac{SA'}{SA} \cdot \frac{SB'}{SB} \cdot \frac{SC'}{SC} \quad (1)$$
Do đó kết luận $\dfrac{V_{S.BCNM}}{V_{S.ABCD}} = \dfrac{4}{9}$ của bạn Thành là sai.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/477/figures/hinh-08-sai-lam-the-tich.svg' | relative_url }}" alt="Hình chóp S.ABCD và thiết diện BCNM">
  <figcaption>Hình chóp $S.ABCD$ và mặt phẳng $(MBC)$ cắt $SD$ tại $N$</figcaption>
</figure>

**Lời giải đúng.** Hình chiếu của $SB$ trên $(ABCD)$ là $AB$ nên góc giữa $SB$ và $(ABCD)$ là $\widehat{SBA} = 60^\circ$. Ta có $\dfrac{SA}{AB} = \tan 60^\circ = \sqrt{3} \Rightarrow SA = a\sqrt{3}$. Do đó:
$$V_{S.ABCD} = \frac{1}{3}SA \cdot S_{ABCD} = \frac{1}{3} \cdot a\sqrt{3} \cdot a \cdot 2a = \frac{2\sqrt{3}}{3}a^3.$$
Vì $ABCD$ là hình chữ nhật nên $S_{ACB} = S_{ACD} = \dfrac{1}{2}S_{ABCD} \Rightarrow V_{S.ACB} = V_{S.ACD} = \dfrac{1}{2}V_{S.ABCD}$.

Do $M$ thuộc đoạn $SA$ và $SA = a\sqrt{3},\ AM = \dfrac{a}{\sqrt{3}}$ nên $\dfrac{SM}{SA} = \dfrac{2}{3}$. Để ý rằng $(MBC) \cap (SAD) = MN$, $(MBC) \cap (ABCD) = BC$, $(SAD) \cap (ABCD) = AD$ và $BC \parallel AD$, nên theo định lí về 3 đường giao tuyến ta có $MN \parallel AD \parallel BC$, dẫn tới $\dfrac{SN}{SD} = \dfrac{SM}{SA} = \dfrac{2}{3}$.

Áp dụng công thức $(1)$:
$$\frac{V_{S.MBC}}{V_{S.ABC}} = \frac{SM}{SA} \cdot \frac{SB}{SB} \cdot \frac{SC}{SC} = \frac{2}{3} \Rightarrow V_{S.MBC} = \frac{2}{3}V_{S.ABC} = \frac{1}{3}V_{S.ABCD},$$
$$\frac{V_{S.MNC}}{V_{S.ADC}} = \frac{SM}{SA} \cdot \frac{SN}{SD} \cdot \frac{SC}{SC} = \frac{4}{9} \Rightarrow V_{S.MNC} = \frac{4}{9}V_{S.ADC} = \frac{2}{9}V_{S.ABCD}.$$

Suy ra:
$$V_{S.BCNM} = V_{S.MBC} + V_{S.MNC} = \left(\frac{1}{3} + \frac{2}{9}\right)V_{S.ABCD} = \frac{5}{9} \cdot \frac{2\sqrt{3}}{3}a^3 = \frac{10\sqrt{3}}{27}a^3.$$
Vậy thể tích khối chóp $S.BCNM$ là $\dfrac{10\sqrt{3}}{27}a^3$ (đvtt).

*Ghi chú.* Bài toán này có thể giải bằng phương pháp tọa độ cũng khá gọn. Tuyên dương các bạn có lời giải đúng từ Hà Nội, Hưng Yên, Hải Dương, Thừa Thiên Huế, Cà Mau và Bến Tre.

## Đáp án nào?
*Đặng Quỳnh Hoa (GV THPT Nghèn, H. Can Lộc, Hà Tĩnh)*

Trong giờ Toán, Thầy giáo đưa một bài tập tương tự câu 11, đề minh họa kì thi THPT Quốc gia năm 2017 như sau: *Tìm giá trị thực của tham số $m$ sao cho hàm số $y = \dfrac{\cos x - 2}{\cos x - m}$ nghịch biến trên khoảng $\left(0; \dfrac{\pi}{2}\right)$.*

- **A.** $m \le 0$ hoặc $1 \le m < 2$
- **B.** $m \le 0$
- **C.** $m \ge 2$
- **D.** $m > 2$

Một bạn học sinh làm như sau: Đặt $t = \cos x$, theo giả thiết $t \in (0; 1)$. Bài toán trở thành: *Tìm giá trị thực của tham số $m$ sao cho hàm số $y = \dfrac{t - 2}{t - m}$ nghịch biến trên khoảng $(0; 1)$*. Khi đó $m$ cần tìm thỏa mãn:
$$\begin{cases} m \notin (0; 1) \\ y' = \dfrac{2 - m}{(t - m)^2} < 0 \end{cases} \Leftrightarrow m > 2.$$
Do đó chọn đáp án **D**. *(Bản in viết nhầm $y = \frac{\cos x - 2}{\cos x - m} < 0$ thay cho $y' < 0$.)*

**Bạn có đồng ý với lời giải trên không, nếu không thì bạn làm thế nào?**
