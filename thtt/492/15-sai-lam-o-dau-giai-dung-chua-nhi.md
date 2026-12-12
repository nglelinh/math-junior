---
layout: thtt_article
title: "Sai lầm ở đâu? & Giải đúng chưa nhỉ? (Kèm Math Jokes)"
slug: 15-sai-lam-o-dau-giai-dung-chua-nhi
section: "Sai lầm ở đâu?"
author: "Cao Ngọc Toàn, KIHIVI"
issue: 492
month: "06"
year: 2018
magazine_pages: "47"
pages: [49]
lang: vi
permalink: /thtt/492/15-sai-lam-o-dau-giai-dung-chua-nhi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/492/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Tìm số điểm cực trị của hàm số!

*(Đề đăng trên TH&TT số 488, tháng 2 năm 2018)*

**Phân tích.** Hàm số $y = x - 3\sqrt[3]{x^2}$ có đạo hàm tại những điểm $x \ne 0$ và không có đạo hàm tại $x = 0$. Nhưng tại những điểm mà hàm số không có đạo hàm thì hàm số vẫn có thể đạt cực trị, do đó ta cần phải xét tại $x = 0$ hàm số có đạt cực trị hay không! Bạn *Tùng* chỉ tìm cực trị tại những điểm hàm số có đạo hàm nên đã tìm thiếu số điểm cực trị.

Ngoài ra bạn *Tùng* đã lập luận không chặt chẽ ở chỗ chỉ xét $y'(x) = 0 \Leftrightarrow x = 8$, rồi kết luận luôn hàm số đạt cực trị tại $x = 8$ mà không lập bảng biến thiên của hàm số để xét xem $y'$ có đổi dấu khi qua $x = 8$ hay không!

**Lời giải đúng.** Tập xác định: $\mathbb{R}$.

$$y' = 1 - \frac{2}{\sqrt[3]{x}}, \qquad y' = 0 \Rightarrow x = 8,$$

và $y'$ không xác định tại $x = 0$. Ta có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/492/figures/hinh-18-sai-lam-bbt.svg' | relative_url }}" alt="Bảng biến thiên của hàm số y = x - 3 căn bậc ba của x^2">
  <figcaption>Bảng biến thiên của hàm số $f(x) = x - 3\sqrt[3]{x^2}$.</figcaption>
</figure>

Suy ra hàm số có **hai** điểm cực trị ($x = 0$ là điểm cực đại và $x = 8$ là điểm cực tiểu). Vậy ta chọn đáp án **C**.

*Nhận xét (KIHIVI):* Các bạn đã phát hiện và phân tích đúng sai lầm: Nguyễn Văn Cảnh (12A8, THPT An Thới, Mỏ Cày Nam, Bến Tre); Lê Ngô Nhật Huy (11A1, THPT Lạc Long Quân, TP. Bến Tre).

---

## Giải đúng chưa nhỉ?

Trong tiết học về số phức, Thầy giáo ra đề toán:

**Đề toán:** *Giải phương trình sau trên tập hợp số phức $\mathbb{C}$:*

$$z^3 - (3 + i)z^2 + (5 + 3i)z - 5i = 0.$$

Một học sinh đã giải như sau:

**Lời giải.** Biến đổi phương trình:

$$z^3 - (3 + i)z^2 + (5 + 3i)z - 5i = 0 \Leftrightarrow z^3 - 3z^2 + 5z - i(z^2 - 3z + 5) = 0 + 0i.$$

Áp dụng định nghĩa hai số phức bằng nhau ta có:

$$\begin{cases} z^3 - 3z^2 + 5z = 0 \\ z^2 - 3z + 5 = 0 \end{cases} \Leftrightarrow z^2 - 3z + 5 = 0 \Leftrightarrow z = \frac{3 \pm i\sqrt{11}}{2}.$$

Vậy phương trình đã cho có hai nghiệm:

$$z_{1,2} = \frac{3}{2} \pm \frac{\sqrt{11}}{2}i.$$

*Theo bạn lời giải trên đúng chưa nhỉ? Cách giải của bạn thế nào?*

*(Cao Ngọc Toàn — GV THPT Tam Giang, Phong Điền, Thừa Thiên Huế)*

---

## Math Jokes

**Theorem 1:** *All numbers are equal to zero.*

**Proof:** Suppose that $a = b$. Then $a = b$, so $a^2 = ab$. By subtracting $b^2$ from the last equality we get $a^2 - b^2 = ab - b^2$, hence $(a + b)(a - b) = b(a - b)$, thus $a + b = b$, therefore finally $a = 0$.

**Theorem 2:** *All positive integers are interesting.*

**Proof:** Assume the contrary. Then there is the lowest non-interesting positive integer. But, hey, that's pretty interesting! A contradiction.
