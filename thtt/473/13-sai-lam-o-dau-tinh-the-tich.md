---
layout: thtt_article
title: "Giải đáp «Giá trị lớn nhất, giá trị nhỏ nhất, đúng chưa?» (Số 469) & Tính thể tích!"
slug: 13-sai-lam-o-dau-tinh-the-tich
section: "Sai lầm ở đâu?"
author: "Kihivi, Nguyễn Văn Xá (GV THPT Yên Phong Số 2, Bắc Ninh)"
issue: 473
month: "11"
year: 2016
magazine_pages: "39"
pages: [41]
lang: vi
permalink: /thtt/473/13-sai-lam-o-dau-tinh-the-tich/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/473/photos/header-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Giá trị lớn nhất, giá trị nhỏ nhất, đúng chưa?
*(Đề đăng trên TH&amp;TT số 469, tháng 7 năm 2016)*

**Phân tích.** Lời giải sai lầm ở chỗ dấu "$=$" ở các BĐT không xảy ra, cụ thể:

$$\max f(x) = 7 \Leftrightarrow \begin{cases} 2x - 5 = -1 \\ \dfrac{8}{x + 1} = 8 \end{cases} \Leftrightarrow \begin{cases} x = 2 \\ x = 0 \end{cases} : \text{ vô lý};$$

$$\min f(x) = -\frac{7}{3} \Leftrightarrow \begin{cases} 2x - 5 = -5 \\ \dfrac{8}{x + 1} = \dfrac{8}{3} \end{cases} \Leftrightarrow \begin{cases} x = 0 \\ x = 2 \end{cases} : \text{ vô lý}.$$

**Lời giải đúng.** Ta có:

$$f(x) = \frac{2x^2 - 3x + 3}{x + 1} = 2(x + 1) + \frac{8}{x + 1} - 7.$$

Vì $0 \le x \le 2$ nên áp dụng BĐT Cauchy ta được:

$$f(x) \ge 2\sqrt{2(x + 1) \cdot \frac{8}{x + 1}} - 7 = 1.$$

$f(x) = 1 \Leftrightarrow 2(x + 1) = \dfrac{8}{x + 1} \Leftrightarrow x = 1$ (vì $0 \le x \le 2$). Vậy $\min f(x) = 1$.

Ta cũng có:

$$f(x) = \frac{2x^2 - 3x + 3}{x + 1} = 3 + \frac{2x(x - 3)}{x + 1} \le 3$$

(do $\dfrac{2x(x - 3)}{x + 1} \le 0$ với mọi $0 \le x \le 2$). Khi $x = 0$ thì $f(x) = 3$. Vậy $\max f(x) = 3$.

*Nhận xét.* Tuyên dương các bạn phát hiện ra sai lầm và đưa ra lời giải đúng ở Vĩnh Phúc, Phú Thọ và Cà Mau. *(Kihivi)*

---

## Tính thể tích!

Trong giờ hình học, thầy giáo đưa ra một bài toán:

*Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình chữ nhật, $AB = a$, $AD = 2a$, $SA \perp (ABCD)$, góc giữa $SB$ và $(ABCD)$ là $60^\circ$. Điểm $M$ thuộc đoạn $SA$ sao cho $AM = \dfrac{a}{\sqrt{3}}$. Mặt phẳng $(MBC)$ cắt $SD$ tại $N$. Tính thể tích khối chóp $S.BCNM$.*

Bạn Thành đã đề xuất lời giải như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/473/figures/sai-lam-tinh-the-tich.svg' | relative_url }}" alt="Hình vẽ Tính thể tích! — Hình chóp S.ABCD và thiết diện MBCN">
  <figcaption>Hình vẽ minh họa bài toán Tính thể tích!</figcaption>
</figure>

Hình chiếu của $SB$ trên $(ABCD)$ là $AB$ nên góc giữa $SB$ và $(ABCD)$ là $\widehat{SBA} = 60^\circ$. Ta có:

$$\frac{SA}{AB} = \tan 60^\circ = \sqrt{3} \Rightarrow SA = a\sqrt{3}.$$

Do đó $V_{S.ABCD} = \dfrac{1}{3}SA \cdot S_{ABCD} = \dfrac{1}{3}SA \cdot AB \cdot AD = \dfrac{1}{3} \cdot a\sqrt{3} \cdot a \cdot 2a = \dfrac{2\sqrt{3}}{3}a^3$.

Vì $M$ thuộc đoạn $SA$ và $SA = a\sqrt{3}$, $AM = \dfrac{a}{\sqrt{3}}$ nên $\dfrac{SM}{SA} = \dfrac{2}{3}$. Để ý rằng $(MBC) \cap (SAD) = MN$, $(MBC) \cap (ABCD) = BC$, $(SAD) \cap (ABCD) = AD$, $BC \parallel AD$, nên theo định lí về $3$ đường giao tuyến của $3$ mặt phẳng phân biệt ta có $MN \parallel AD \parallel BC$.

Dẫn tới $\dfrac{SN}{SD} = \dfrac{SM}{SA} = \dfrac{2}{3}$. Ta có

$$\frac{V_{S.BCNM}}{V_{S.ABCD}} = \frac{SM}{SA} \cdot \frac{SB}{SB} \cdot \frac{SC}{SC} \cdot \frac{SN}{SD} = \frac{4}{9} \Rightarrow V_{S.BCNM} = \frac{4}{9} V_{S.ABCD} = \frac{4}{9} \cdot \frac{2\sqrt{3}}{3}a^3 = \frac{8\sqrt{3}}{27}a^3.$$

*Bạn có tìm được kết quả như của Thành không?*

*Nguyễn Văn Xá (GV THPT Yên Phong Số 2, Bắc Ninh)*
