---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài toán 114 – Đề bài toán 116)"
slug: "du-lich-the-gioi-qua-cac-bai-toan-hay-114-116"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu"
issue: 586
month: 4
year: 2026
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/586/du-lich-the-gioi-qua-cac-bai-toan-hay-114-116/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải bài toán 114

**BÀI TOÁN 114 (AIME 1997).** *Cho hàm số $f(x)$ xác định bởi $f(x) = \dfrac{ax + b}{cx + d}$, trong đó $a, b, c, d$ là các số thực khác $0$ có các tính chất: $f(19) = 19$, $f(97) = 97$ và $f(f(x)) = x$ với mọi giá trị của $x \ne -\dfrac{d}{c}$. Tìm miền giá trị của $f$.*

**Lời giải.**

**Cách 1** *(Của bạn Nguyễn Hùng Cường, phường An Nhơn, Gia Lai).*

Ta có:

$$f(f(x)) = x, \;\forall x \ne -\frac{d}{c} \Leftrightarrow \frac{a \cdot \dfrac{ax + b}{cx + d} + b}{c \cdot \dfrac{ax + b}{cx + d} + d} = x, \;\forall x \ne -\frac{d}{c}$$

$$\Leftrightarrow \frac{(a^2 + bc)x + b(a + d)}{c(a + d)x + bc + d^2} = x, \;\forall x \ne -\frac{d}{c}$$

$$\Leftrightarrow c(a + d)x^2 + (d^2 - a^2)x - b(a + d) = 0, \;\forall x \ne -\frac{d}{c}$$

$$\Leftrightarrow \begin{cases} c(a + d) = 0 \\ d^2 - a^2 = 0 \\ b(a + d) = 0 \end{cases} \Leftrightarrow a = -d \quad (\text{do } a, b, c, d \text{ khác } 0).$$

Vậy $f(x) = \dfrac{-dx + b}{cx + d}$. Mà $f(19) = 19,\; f(97) = 97$ nên ta có:

$$\frac{-19d + b}{19c + d} = 19 \quad \text{và} \quad \frac{-97d + b}{97c + d} = 97$$

$$\Leftrightarrow \begin{cases} 19^2 c + 19 \cdot 2d - b = 0 \\ 97^2 c + 97 \cdot 2d - b = 0 \end{cases} \Leftrightarrow \begin{cases} 19^2 c + 19 \cdot 2d - b = 0 \\ (97^2 - 19^2)c + (97 - 19) \cdot 2d = 0 \end{cases}$$

$$\Leftrightarrow \begin{cases} 19^2 c + 19 \cdot 2d - b = 0 \\ 116c + 2d = 0 \end{cases} \Leftrightarrow \begin{cases} b = -1843c \\ d = -58c \end{cases}$$

Mà $a = -d$ và $c \ne 0$ nên ta có:

$$f(x) = \frac{-dx + b}{cx + d} = \frac{58cx - 1843c}{cx - 58c} = \frac{58x - 1843}{x - 58} = 58 + \frac{1521}{x - 58}, \quad \forall x \ne 58.$$

Mặt khác biểu thức $\dfrac{1521}{x - 58}$ nhận mọi giá trị thực khác $0$ nên miền giá trị của $f$ là $\mathbb{R} \setminus \{58\}$.

**Cách 2.** Từ giả thiết kéo theo $f$ là hàm nghịch đảo của chính nó. Hàm nghịch đảo có thể được tìm bằng cách giải phương trình $x = \dfrac{ay + b}{cy + d}$ theo $y$. Điều này kéo theo $f^{-1}(x) = \dfrac{dx - b}{-cx + a}$. Vì vậy các số khác không $a, b, c, d$ tương ứng phải tỷ lệ với $d, -b, -c, a$. Điều này kéo theo $a = -d$. Phần còn lại tương tự như cách giải trên.

*Nhận xét.* Sau khi tìm được $f(x) = \dfrac{58x - 1843}{x - 58}$ thì có thể trực tiếp khảo sát hàm này để thấy miền giá trị của nó là $\mathbb{R} \setminus \{58\}$. Ngoài bạn Cường, bạn Vũ Đức Duy (TP. Hồ Chí Minh) cũng có lời giải đúng cho bài toán này.
*(Như Hoàng — Hà Nội)*

## Đề bài toán 116

*Sau đây là bài tập đề nghị. Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 30/4/2026.*

**BÀI TOÁN 116.** *Cho $n$ điểm trong mặt phẳng, với $n > 4$, trong đó không có $3$ điểm nào thẳng hàng. Chứng minh rằng có ít nhất $\dfrac{(n - 3)(n - 4)}{2}$ tứ giác lồi tạo thành có các đỉnh nằm trong số $n$ điểm đó.*

*(Khánh Hữu — Hà Nội)*
