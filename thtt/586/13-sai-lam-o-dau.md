---
layout: thtt_article
title: "Sai lầm ở đâu? (Giải đáp kỳ 582 – Đếm số tứ giác!)"
slug: "sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Kihivi – Thân Văn Dự"
issue: 586
month: 4
year: 2026
magazine_pages: "47, 13"
pages: "47, 13"
lang: vi
permalink: /thtt/586/sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Lời giải có đúng không?

*(Đề đăng trên TH&TT số 582, tháng 12 năm 2025)*

**Phân tích sai lầm.** Xác định diện tích phần chung giữa miền nghiệm $(H)$ và miền hình vuông $ABCO$ chưa đúng (chưa xét đầy đủ các trường hợp). Hình vẽ trên chỉ là một trường hợp (cạnh hình vuông $ABCO$ là $a \ge 2$), dẫn đến kết quả $a = \dfrac{\sqrt{5}}{2}$ (loại).

**Lời giải đúng như sau.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art13-fig01.svg' | relative_url }}" alt="Miền nghiệm bất phương trình 2x + y >= 2 và hình vuông ABCO">
</figure>

Miền nghiệm của BPT $2x + y \ge 2$ là nửa mặt phẳng không bị gạch kể cả đường thẳng $d$. Gọi $S$ là diện tích phần chung giữa miền nghiệm $(H)$ và miền hình vuông $ABCO$. Ta có $B(a; a)$, $C(0; a)$.

PT $CB$: $y = a$. Khi đó $CB \cap d = G\!\left(1 - \dfrac{a}{2};\; a\right)$.

PT $AB$: $x = a$. Khi đó $AB \cap d = H(a;\; 2 - 2a)$.

- **TH1:** $0 < a \le 1$. Khi đó $B(a; a)$ thuộc miền nghiệm của bất phương trình $2x + y \ge 2$ khi và chỉ khi $2a + a \ge 2 \Leftrightarrow a \ge \dfrac{2}{3}$. Đối chiếu ĐK ta được $\dfrac{2}{3} \le a \le 1$.

Ta có:

$$S = S_{\triangle BGH} = \frac{1}{2}BG \cdot BH = \frac{1}{2}\left\lvert 1 - \frac{3a}{2} \right\rvert \cdot \lvert 2 - 3a \rvert = \frac{1}{4}(2 - 3a)^2.$$

Vậy $\dfrac{1}{4}(2 - 3a)^2 = \dfrac{1}{4} \Leftrightarrow (2 - 3a)^2 = 1 \Leftrightarrow a = \dfrac{1}{3}$ (loại), $a = 1$ (thỏa mãn).

- **TH2:** $1 < a < 2$. Ta có:

$$S = S_{ABCO} - S_{COEG} = OA^2 - \frac{1}{2}CO \cdot (CG + OE) = a^2 - \frac{1}{2} \cdot a \cdot \left[\left(1 - \frac{a}{2}\right) + 1\right] = \frac{5}{4}a^2 - a.$$

Vậy $\dfrac{5}{4}a^2 - a = \dfrac{1}{4} \Leftrightarrow 5a^2 - 4a - 1 = 0 \Leftrightarrow a = 1$ (loại), $a = -\dfrac{1}{4}$ (loại).

- **TH3:** $a \ge 2$. Ta có:

$$S = S_{ABCO} - S_{\triangle OEF} = OA^2 - \frac{1}{2}OE \cdot OF = a^2 - \frac{1}{2} \cdot 1 \cdot 2 = a^2 - 1.$$

Vậy $a^2 - 1 = \dfrac{1}{4} \Leftrightarrow a^2 = \dfrac{5}{4} \Leftrightarrow a = \pm\dfrac{\sqrt{5}}{2}$ (loại).

**Đáp số:** $a = 1$.

*Nhận xét.* Hoan nghênh các bạn Nguyễn Hùng Cường (Gia Lai) và Vũ Đức Duy (TP. Hồ Chí Minh) đã phát hiện được sai lầm và đưa ra lời giải đúng.
*(Kihivi)*

## Đếm số tứ giác!

Trong giờ bài tập Toán, thầy giáo đưa ra bài toán. Sau một lúc suy nghĩ bạn Minh đã xung phong lên bảng trình bày.

**Đề bài:** *Cho một đa giác đều $(H)$ có $21$ đỉnh. Người ta lập một tứ giác có $4$ đỉnh là $4$ đỉnh của $(H)$. Tìm số tứ giác được lập thành mà không có cạnh nào là cạnh của đa giác $(H)$.*

**Lời giải của bạn Minh:**

Số tứ giác có $4$ đỉnh là các đỉnh của đa giác $(H)$ bằng $C_{21}^4$. Để lập một tứ giác có ít nhất một cạnh là cạnh của đa giác $(H)$:
- *Bước 1:* Chọn $1$ cạnh của đa giác $(H)$ làm cạnh của tứ giác, có $21$ cách.
- *Bước 2:* Chọn $2$ đỉnh từ $19$ đỉnh còn lại của đa giác $(H)$ làm $2$ đỉnh còn lại cho tứ giác, có $C_{19}^2$ cách.

Số tứ giác có các đỉnh là đỉnh của đa giác $(H)$ và có ít nhất một cạnh là cạnh của đa giác $(H)$ là $21 \cdot C_{19}^2$.

Suy ra số tứ giác được lập thành mà không có cạnh nào là cạnh của đa giác $(H)$ là:

$$C_{21}^4 - 21 \cdot C_{19}^2 = 2394.$$

*Theo em lời giải của bạn Minh đã đúng chưa? Nếu là em thì em sẽ giải bài toán trên như thế nào?*
*(Thân Văn Dự — GV THPT Lạng Giang số 1, Bắc Ninh)*
