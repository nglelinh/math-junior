---
layout: thtt_article
title: "Sai lầm ở đâu? Giải đáp số 494 & Nghiệm vô tỷ của phương trình vô tỷ"
slug: 15-sai-lam-o-dau-nghiem-vo-ty-cua-phuong-trinh-vo-ty
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Trần Hữu (GV THPT Cù Huy Cận, Vũ Quang, Hà Tĩnh)"
issue: 498
month: "12"
year: 2018
magazine_pages: "47"
pages: [49, 54]
lang: vi
permalink: /thtt/498/15-sai-lam-o-dau-nghiem-vo-ty-cua-phuong-trinh-vo-ty/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/498/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Điều kiện để phương trình có nghiệm duy nhất! *(Đề đăng trên TH&TT số 494, tháng 8 năm 2018)*

**Phân tích sai lầm.** Lời giải của *Quỳnh* sai ở lập luận: *Để PT $(1)$ có nghiệm duy nhất khi và chỉ khi PT $(2)$ có nghiệm kép khác $2$.* Lập luận này dẫn đến thiếu mất trường hợp PT $(2)$ có hai nghiệm phân biệt trong đó có một nghiệm $x = 2$.

**Lời giải đúng.** ĐK: $x \ne 2$. Khi đó

$$(1) \Leftrightarrow x - m + (3 - x)(x - 2) = (x - 2)^2 \Leftrightarrow 2x^2 - 10x + 10 + m = 0. \qquad (2)$$

PT $(1)$ có nghiệm duy nhất khi và chỉ khi PT $(2)$ có nghiệm kép khác $2$ hoặc PT $(2)$ có hai nghiệm phân biệt trong đó có một nghiệm $x = 2$.

- **TH1:** PT $(2)$ có nghiệm kép khác $2$. Điều kiện tương đương với:

$$\begin{cases} \Delta' = (-5)^2 - 2(10 + m) = 0 \\ 2\cdot 2^2 - 10\cdot 2 + 10 + m \ne 0 \end{cases} \Leftrightarrow \begin{cases} m = \dfrac{5}{2} \\ m \ne 2 \end{cases} \Leftrightarrow m = \dfrac{5}{2}.$$

- **TH2:** PT $(2)$ có hai nghiệm phân biệt trong đó có một nghiệm $x = 2$. Thay $x = 2$ vào $(2)$ ta có $2\cdot 2^2 - 10\cdot 2 + 10 + m = 0 \Leftrightarrow m = 2$. Khi đó $(2) \Leftrightarrow 2x^2 - 10x + 12 = 0 \Leftrightarrow \left[\begin{array}{l} x = 2 \\ x = 3 \end{array}\right. \Rightarrow m = 2$ thỏa mãn.

Vậy có 2 giá trị $m$ thỏa bài toán là $m = \dfrac{5}{2}$ và $m = 2$.

*(Khen ngợi các bạn phát hiện sai lầm và giải đúng từ Nam Định, Hà Nội, Bắc Ninh, Hưng Yên, Hà Tĩnh, Thừa Thiên Huế, Bến Tre.)*

*KIHIVI*

## Đề kỳ này: Nghiệm vô tỷ của phương trình vô tỷ

Trong giờ luyện tập Toán ở lớp 10A, thầy giáo đưa ra bài toán: *Giải phương trình*

$$2x - 1 - 4\sqrt{x + 3} = 2\sqrt{8x^2 - 7x + 5}. \qquad (1)$$

Sau một lúc suy nghĩ, bạn *Tú* đã xung phong lên bảng giải như sau: ĐK: $x \ge -3$ $(*)$.

Đặt $a = 2x - 1,\; b = \sqrt{x + 3}$ ($b \ge 0$). Khi đó ta có $8x^2 - 7x + 5 = 2a^2 + b^2$. Suy ra PT $(1)$ trở thành:

$$a - 4b = 2\sqrt{2a^2 + b^2} \Leftrightarrow 7a^2 + 8ab - 12b^2 = 0 \Leftrightarrow (7a - 6b)(a + 2b) = 0 \Leftrightarrow \left[\begin{array}{l} 7a = 6b \\ a = -2b \end{array}\right.$$

*(Chú ý: bản in gốc viết nhầm $a - 4a$ ở bước thế, thực chất là $a - 4b$.)*

- Với $7a = 6b$ ta có:

$$7(2x - 1) = 6\sqrt{x + 3} \Leftrightarrow \begin{cases} 2x - 1 \ge 0 \\ 49(2x - 1)^2 = 36(x + 3) \end{cases} \Leftrightarrow \begin{cases} x \ge \dfrac{1}{2} \\ 196x^2 - 232x - 59 = 0 \end{cases} \Leftrightarrow x = \dfrac{3\sqrt{695} + 58}{98}.$$

Đối chiếu nghiệm này với ĐK $(*)$ ta thấy thỏa mãn.

- Với $a = -2b$ ta có:

$$2x - 1 = -2\sqrt{x + 3} \Leftrightarrow \begin{cases} x \le \dfrac{1}{2} \\ (2x - 1)^2 = 4(x + 3) \end{cases} \Leftrightarrow \begin{cases} x \le \dfrac{1}{2} \\ 4x^2 - 8x - 11 = 0 \end{cases} \Leftrightarrow x = \dfrac{2 - \sqrt{15}}{2}.$$

Đối chiếu nghiệm này với ĐK $(*)$ ta thấy thỏa mãn. Vậy PT đã cho có hai nghiệm $x = \dfrac{3\sqrt{695} + 58}{98},\; x = \dfrac{2 - \sqrt{15}}{2}$.

*Cả lớp ồ lên thán phục lời giải của Tú. Theo bạn thì lời giải trên đúng chưa?*

*Nguyễn Trần Hữu (GV THPT Cù Huy Cận, Vũ Quang, Hà Tĩnh)*
