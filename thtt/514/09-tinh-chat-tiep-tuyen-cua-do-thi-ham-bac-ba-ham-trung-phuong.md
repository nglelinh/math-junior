---
layout: thtt_article
title: "Tính chất tiếp tuyến của đồ thị hàm bậc ba, hàm trùng phương"
slug: 09-tinh-chat-tiep-tuyen-cua-do-thi-ham-bac-ba-ham-trung-phuong
section: "Chuẩn bị cho kì thi THPT Quốc gia"
author: "Lê Xuân Vinh (Thị trấn Diên Khánh, Khánh Hòa)"
issue: 514
month: "04"
year: 2020
magazine_pages: "37–41"
pages: [39, 40, 41, 42, 43]
lang: vi
permalink: /thtt/514/09-tinh-chat-tiep-tuyen-cua-do-thi-ham-bac-ba-ham-trung-phuong/
---

<figure class="thtt-fig thtt-header">
<img src="{{ '/public/thtt/514/photos/header-chuan-bi-thpt-qg.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kì thi THPT Quốc gia">
</figure>

Bài viết trình bày hai tính chất đặc biệt về cặp tiếp tuyến vuông góc của đồ thị hàm bậc ba và các tiếp tuyến song song của đồ thị hàm trùng phương, kèm theo các thí dụ minh họa và bài tập luyện tập.

## 1. Tính chất 1 (Tiếp tuyến vuông góc của đồ thị hàm bậc ba)

Cho hàm số $y = ax^3 + bx^2 + cx + d$ ($a \ne 0$) có đồ thị $(C)$ và điểm $M(x_0; y_0) \in (C)$.
- **Trường hợp 1:** Nếu $b^2 - 3ac \le 0$ thì không có hai tiếp tuyến nào của $(C)$ vuông góc với nhau.
- **Trường hợp 2:** Nếu $b^2 - 3ac > 0$, đặt (với $a > 0$; khi $a < 0$ thì đổi vai trò $A \leftrightarrow D$ và $B \leftrightarrow C$):

$$A = \frac{-b - \sqrt{b^2 - 3ac + \dfrac{9a^2}{b^2 - 3ac} } }{3a}, \quad B = \frac{-b - \sqrt{b^2 - 3ac} }{3a}, \quad C = \frac{-b + \sqrt{b^2 - 3ac} }{3a}, \quad D = \frac{-b + \sqrt{b^2 - 3ac + \dfrac{9a^2}{b^2 - 3ac} } }{3a}.$$

Khi đó:
  + Nếu $x_0 \in (-\infty; A) \cup (B; C) \cup (D; +\infty)$ thì có đúng **hai** tiếp tuyến của $(C)$ vuông góc với tiếp tuyến tại $M(x_0; y_0)$.
  + Nếu $x_0 \in \{A; D\}$ thì có đúng **một** tiếp tuyến của $(C)$ vuông góc với tiếp tuyến tại $M(x_0; y_0)$ (chính là tiếp tuyến tại điểm uốn $U\left(-\dfrac{b}{3a}; f\left(-\dfrac{b}{3a}\right)\right)$).
  + Nếu $x_0 \in (A; B] \cup [C; D)$ thì **không có** tiếp tuyến nào của $(C)$ vuông góc với tiếp tuyến tại $M(x_0; y_0)$.

**Chứng minh.** Xét $a > 0$, $f'(x) = 3ax^2 + 2bx + c$.
- Khi $b^2 - 3ac \le 0$ thì $f'(x) \ge 0$ với mọi $x$, nên $f'(x_1)f'(x_2) \ge 0 \ne -1$, không có hai tiếp tuyến vuông góc.
- Khi $b^2 - 3ac > 0$, điều kiện vuông góc tại $M_1(x_1; y_1), M_2(x_2; y_2)$ là $f'(x_1)f'(x_2) = -1$. Đặt $\alpha = f'(x_2) = 3ax_2^2 + 2bx_2 + c$, ta thu được phương trình theo $x_1$:

$$3a\alpha x_1^2 + 2b\alpha x_1 + c\alpha + 1 = 0 \quad (2).$$

  + Với $\alpha = 0$ ($x_2 \in \{B; C\}$): phương trình (2) vô nghiệm.
  + Với $\alpha \ne 0$, biệt thức thu gọn là $\Delta' = (b^2 - 3ac)\alpha^2 - 3a\alpha$:
    - $\Delta' = 0 \Leftrightarrow \alpha = \dfrac{3a}{b^2 - 3ac} \Leftrightarrow x_2 \in \{A; D\}$: (2) có nghiệm kép $x_1 = -\dfrac{b}{3a}$.
    - $\Delta' < 0 \Leftrightarrow 0 < \alpha < \dfrac{3a}{b^2 - 3ac} \Leftrightarrow x_2 \in (A; B) \cup (C; D)$: (2) vô nghiệm.
    - $\Delta' > 0 \Leftrightarrow \alpha < 0$ hoặc $\alpha > \dfrac{3a}{b^2 - 3ac} \Leftrightarrow x_2 \in (-\infty; A) \cup (B; C) \cup (D; +\infty)$: (2) có hai nghiệm phân biệt đối xứng nhau qua điểm uốn $U$.

**Thí dụ 1.** *Cho hàm số $y = \dfrac{x^3}{3} - x^2 + 4$ có đồ thị $(C)$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/514/figures/hinh-23-ham-bac-ba.svg' | relative_url }}" alt="Đồ thị hàm số y = x^3/3 - x^2 + 4">
<figcaption>Đồ thị hàm số $y = \dfrac{x^3}{3} - x^2 + 4$.</figcaption>
</figure>

Ta tính được $A = 1 - \sqrt{2}$, $B = 0$, $C = 2$, $D = 1 + \sqrt{2}$ và điểm uốn $U\left(1; \dfrac{10}{3}\right)$. Theo Tính chất 1:
- Với $x \in (-\infty; 1 - \sqrt{2}) \cup (0; 2) \cup (1 + \sqrt{2}; +\infty)$, tiếp tuyến tại $x$ vuông góc với đúng hai tiếp tuyến khác của $(C)$ (hai tiếp điểm đối xứng qua $U$).
- Với $x \in (1 - \sqrt{2}; 0] \cup [2; 1 + \sqrt{2})$, không có tiếp tuyến nào vuông góc.
- Tại $M_1\left(1 - \sqrt{2}; \dfrac{10 + \sqrt{2} }{3}\right)$ và $M_2\left(1 + \sqrt{2}; \dfrac{10 - \sqrt{2} }{3}\right)$, tiếp tuyến vuông góc với đúng một tiếp tuyến của $(C)$ (tại điểm uốn $U$).

## 2. Tính chất 2 (Tiếp tuyến song song của đồ thị hàm trùng phương)

Cho hàm số $y = ax^4 + bx^2 + c$ ($a \ne 0$) có đồ thị $(C)$ và $M(x_0; y_0) \in (C)$.
- **Trường hợp 1:** Nếu $ab \ge 0$ thì không có tiếp tuyến nào của $(C)$ song song với tiếp tuyến tại $M(x_0; y_0)$.
- **Trường hợp 2:** Nếu $ab < 0$, đặt $A = \sqrt{-\dfrac{b}{6a} }$ và $B = \sqrt{-\dfrac{b}{2a} }$. Khi đó:
  + Nếu $x_0 \in (-\infty; -2A) \cup (2A; +\infty)$: không có tiếp tuyến nào song song.
  + Nếu $x_0 \in \{-2A; -B; -A; 0; A; B; 2A\}$: có đúng **một** tiếp tuyến song song.
  + Nếu $x_0 \in (-2A; 2A) \setminus \{-B; -A; 0; A; B\}$: có đúng **hai** tiếp tuyến song song.

**Chứng minh.** Xét $a > 0$, $f'(x) = 4ax^3 + 2bx$. Điều kiện hai tiếp tuyến tại $x_1 \ne x_2$ song song là $f'(x_1) = f'(x_2)$, dẫn tới:

$$2ax_1^2 + 2ax_2x_1 + 2ax_2^2 + b = 0 \quad (1),$$

có $\Delta' = -3a^2x_2^2 - 2ab$.
- Nếu $ab \ge 0$ thì $\Delta' \le 0$ (dấu bằng chỉ khi $b = 0, x_2 = 0$ kéo theo $x_1 = x_2$, loại), nên không có tiếp tuyến song song.
- Nếu $ab < 0$:
  + $\Delta' < 0 \Leftrightarrow x_2 \in (-\infty; -2A) \cup (2A; +\infty)$: (1) vô nghiệm.
  + $\Delta' = 0 \Leftrightarrow x_2 \in \{-2A; 2A\}$: (1) có nghiệm kép $x_1 = -\dfrac{x_2}{2} \in \{A; -A\}$.
  + $\Delta' > 0 \Leftrightarrow x_2 \in (-2A; 2A)$: (1) có hai nghiệm phân biệt. Riêng tại $x_2 = \pm B$, tiếp tuyến tại $-B$ và $B$ trùng nhau (cùng nằm ngang qua hai cực tiểu), và tại $x_2 = \pm A$, một nghiệm trùng $x_1 = x_2$, nên tại các điểm $\{-B; -A; 0; A; B\}$ chỉ còn đúng một tiếp tuyến song song phân biệt.

*Nhận xét:* Nếu ba tiếp tuyến của $(C)$ tại $x_1, x_2, x_3$ đôi một song song thì $x_1 + x_2 + x_3 = 0$.

**Thí dụ 2.** *Cho hàm số $y = x^4 - 6x^2 + 1$ có đồ thị $(C)$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/514/figures/hinh-24-ham-trung-phuong.svg' | relative_url }}" alt="Đồ thị hàm số y = x^4 - 6x^2 + 1">
<figcaption>Đồ thị hàm số $y = x^4 - 6x^2 + 1$.</figcaption>
</figure>

Ta có $A = 1$, $B = \sqrt{3}$. Theo Tính chất 2:
- Với $x \in (-\infty; -2) \cup (2; +\infty)$: không có tiếp tuyến song song.
- Với $x \in (-2; 2) \setminus \{\pm\sqrt{3}; \pm 1; 0\}$: có đúng hai tiếp tuyến song song.
- Với $x \in \{\pm 2; \pm\sqrt{3}; \pm 1; 0\}$: có đúng một tiếp tuyến song song.

## 3. Một số bài toán vận dụng

**Bài toán 1.** *Cho $y = f(x) = -x^3 + x^2 + x + 2$ có đồ thị $(C)$. Hai điểm $P(\alpha; f(\alpha)), Q(\beta; f(\beta))$ ($\alpha < \beta$) thuộc $(C)$ sao cho với mọi $M \in (C)$ có $\alpha < x_M < \beta$, tiếp tuyến tại $M$ không vuông góc với bất kì tiếp tuyến nào của $(C)$. Tìm giá trị lớn nhất của $\beta - \alpha$.*

**Lời giải.** Ta có $A = -\dfrac{1}{2}$, $B = -\dfrac{1}{3}$, $C = 1$, $D = \dfrac{7}{6}$. Theo Tính chất 1, $(\alpha; \beta) \subset \left[-\dfrac{1}{2}; -\dfrac{1}{3}\right]$ hoặc $(\alpha; \beta) \subset \left[1; \dfrac{7}{6}\right]$. Do đó $(\beta - \alpha)_{\max} = \dfrac{1}{6}$, đạt tại $(\alpha; \beta) = \left(-\dfrac{1}{2}; -\dfrac{1}{3}\right)$ hoặc $\left(1; \dfrac{7}{6}\right)$.

**Bài toán 2.** *Cho $y = f(x) = x^4 - 2x^2 + 3$ có đồ thị $(C)$. Hai điểm $P(\alpha; f(\alpha)), Q(\beta; f(\beta))$ ($\alpha < \beta$) thuộc $(C)$ mà tiếp tuyến tại $P, Q$ song song với đúng một tiếp tuyến của $(C)$. Tìm giá trị nhỏ nhất của $\beta - \alpha$.*

**Lời giải.** Ta có $A = \dfrac{\sqrt{3} }{3}$, $B = 1$. Theo Tính chất 2, $\alpha, \beta \in \left\{\pm\dfrac{2\sqrt{3} }{3}; \pm\dfrac{\sqrt{3} }{3}; \pm 1; 0\right\}$. Suy ra $(\beta - \alpha)_{\min} = \dfrac{2\sqrt{3} - 3}{3}$ khi $(\alpha; \beta) = \left(-\dfrac{2\sqrt{3} }{3}; -1\right)$ hoặc $\left(1; \dfrac{2\sqrt{3} }{3}\right)$.

### Bài tập tự luyện

- **Bài toán 3.** Cho $y = -\dfrac{x^4}{4} + 8x^2 + 1$ có đồ thị $(C)$. Tìm tọa độ hai điểm $M, N \in (C)$ sao cho tiếp tuyến tại $M, N$ song song với đúng một tiếp tuyến của $(C)$ đồng thời khoảng cách $MN$ ngắn nhất.
- **Bài toán 4.** Cho $y = f(x) = -\dfrac{1}{3}x^3 - 2x^2 + 1$. Hai điểm $P, Q \in (C)$ ($x_P < x_Q$) sao cho mọi $M \in (C)$ với $x_P < x_M < x_Q$ không có tiếp tuyến nào vuông góc với tiếp tuyến tại $M$. Tìm giá trị lớn nhất của $f(x_P) - f(x_Q)$.
- **Bài toán 5.** Cho $y = x^4 - 3x^2 + 2$. Ba điểm trên $(C)$ có hoành độ $x_1, x_2, x_3$ thỏa mãn $x_1x_2x_3 = \dfrac{1}{8}$ và tiếp tuyến tại ba điểm đó song song nhau. Tìm $f'(x_1)$.
- **Bài toán 6.** Cho $y = x^4 - 3x^2$. Ba điểm trên $(C)$ có hoành độ $x_1, x_2, x_3$ mà tiếp tuyến tại đó cùng song song với $2x + y + 1 = 0$. Tính $E = x_1x_2x_3(x_1x_2 + x_2x_3 + x_3x_1)$.
- **Bài toán 7.** $x_1, x_2$ là hoành độ hai điểm cùng phía đối với trục tung trên $y = -2x^4 + \dfrac{x^2}{2} + 1$ mà tiếp tuyến tại đó vuông góc nhau. Tìm GTNN của $\lvert x_1 - x_2 \rvert$.
- **Bài toán 8.** $x_1, x_2$ là hoành độ hai điểm trên $y = 2x^4$ mà tiếp tuyến tại đó vuông góc nhau. Tìm GTNN của $\lvert x_1 - x_2 \rvert$.
- **Bài toán 9.** Cho $y = \dfrac{1}{3}x^3 - x^2 + 4$. Hai điểm $P, Q \in (C)$ ($x_P < x_Q$) sao cho mọi $M \in (C)$ có $x_P < x_M < x_Q$ không có tiếp tuyến nào vuông góc với tiếp tuyến tại $M$. Tìm giá trị lớn nhất của $x_Q - x_P$.
