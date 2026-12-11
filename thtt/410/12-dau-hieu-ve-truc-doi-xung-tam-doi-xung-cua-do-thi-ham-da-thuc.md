---
layout: thtt_article
title: "Dấu hiệu về trục đối xứng, tâm đối xứng của đồ thị hàm đa thức"
slug: "12-dau-hieu-ve-truc-doi-xung-tam-doi-xung-cua-do-thi-ham-da-thuc"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Văn Nhiệm (GV trường THPT chuyên Lam Sơn, Thanh Hóa)"
issue: 410
month: "08"
year: 2011
magazine_pages: "29–31"
pages: "29–31"
lang: vi
permalink: /thtt/410/12-dau-hieu-ve-truc-doi-xung-tam-doi-xung-cua-do-thi-ham-da-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/410/photos/header-dien-dan.webp' | relative_url }}" alt="Diễn đàn dạy học toán">
</figure>

Trục đối xứng và tâm đối xứng của đồ thị hàm số là những tính chất hình học hay của hàm số. Bài viết này giới thiệu một phương pháp sử dụng đạo hàm để nhận biết và tìm trục đối xứng, tâm đối xứng cho đồ thị các hàm đa thức.

### I. Kiến thức cần nhớ

Cho $f(x) = a_0 + a_1 x + \dots + a_n x^n$ ($a_n \ne 0$) $(1)$ là đa thức hệ số thực, đồ thị là $(C)$.
- Nếu $f(x)$ là hằng số hoặc nhị thức bậc nhất thì mọi đường thẳng vuông góc với $(C)$ đều là trục đối xứng và mọi điểm thuộc $(C)$ đều là tâm đối xứng.
- Với $\deg f = n \ge 2$:
  - Nếu $(C)$ có tâm đối xứng thì $n$ lẻ và tâm đối xứng thuộc $(C)$.
  - Nếu $(C)$ có trục đối xứng thì $n$ chẵn và trục đối xứng cùng phương với trục $Oy$.

Khai triển Taylor của $f(x)$ tại $x_0$:

$$f(x) = f(x_0) + \frac{f'(x_0)}{1!}(x - x_0) + \dots + \frac{f^{(n)}(x_0)}{n!}(x - x_0)^n. \tag{3}$$

Tịnh tiến hệ trục tọa độ theo vectơ $\overrightarrow{OI} = (x_0; f(x_0))$ với $x = X + x_0$, $y = Y + f(x_0)$, phương trình của $(C)$ trong hệ trục $IXY$ là

$$Y = \frac{f'(x_0)}{1!}X + \frac{f''(x_0)}{2!}X^2 + \dots + \frac{f^{(n)}(x_0)}{n!}X^n. \tag{4}$$

Từ $(4)$, $(C)$ nhận $x = x_0$ làm trục đối xứng khi và chỉ khi $(4)$ là hàm chẵn, và nhận $I(x_0; f(x_0))$ làm tâm đối xứng khi và chỉ khi $(4)$ là hàm lẻ.

**Mệnh đề 1.** *Đồ thị hàm đa thức $y = f(x)$ ($\deg f \ge 2$) nhận đường thẳng $x = x_0$ làm trục đối xứng khi và chỉ khi $x_0$ là nghiệm của các phương trình $f^{(2k+1)}(x) = 0, \; \forall k \in \mathbb{N}$.*

**Mệnh đề 2.** *Đồ thị hàm đa thức $y = f(x)$ ($\deg f \ge 2$) nhận điểm $I(x_0; f(x_0))$ làm tâm đối xứng khi và chỉ khi $x_0$ là nghiệm của các phương trình $f^{(2k)}(x) = 0, \; \forall k \in \mathbb{N}^*$.*

**Hệ quả.** *Phương trình $f(x) = a_{2n}x^{2n} + a_{2n-1}x^{2n-1} + \dots + a_0 = 0$ ($a_{2n} \ne 0, n \in \mathbb{N}^*$) chuyển được về dạng $a_{2n}X^n + A_{n-1}X^{n-1} + \dots + A_0 = 0$ khi và chỉ khi đồ thị hàm số $y = f(x)$ có trục đối xứng cùng phương với trục $Oy$.*

### II. Một số thí dụ áp dụng

**Thí dụ 1.** *Giải phương trình $x^4 - 2x^3 + x - \dfrac{1}{4} = 0$.*

*Phân tích.* Đặt $f(x) = x^4 - 2x^3 + x - \dfrac{1}{4}$, ta thấy $f'(x)$ và $f'''(x)$ cùng nhận $x = \dfrac{1}{2}$ làm nghiệm nên đồ thị nhận $x = \dfrac{1}{2}$ làm trục đối xứng.

**Lời giải.** Đặt $x = \dfrac{1}{2} + X$, PT trở thành $X^4 - \dfrac{3}{2}X^2 + \dfrac{1}{16} = 0 \Leftrightarrow X = \pm\sqrt{\dfrac{3}{4} \pm \sqrt{\dfrac{1}{2}}}$. Vậy $x = \dfrac{1}{2} \pm \sqrt{\dfrac{3}{4} \pm \sqrt{\dfrac{1}{2}}}$. $\square$

---

**Thí dụ 2.** *Tìm $a$ để đồ thị hàm số $y = x^4 + 4ax^3 - 2x^2 - 12ax$ có trục đối xứng.*

**Lời giải.** Ta có $y' = 4x^3 + 12ax^2 - 4x - 12a$, $y'' = 12x^2 + 24ax - 4$, $y''' = 24x + 24a$. Theo Mệnh đề 1, đồ thị có trục đối xứng khi và chỉ khi hệ $\begin{cases} 4x^3 + 12ax^2 - 4x - 12a = 0 \\ 24x + 24a = 0 \end{cases}$ có nghiệm. Tìm được $a \in \{-1; 0; 1\}$. $\square$

---

**Thí dụ 3.** *Chứng minh rằng nếu phương trình $f(x) = ax^4 + bx^3 + cx^2 + dx + e = 0$ ($a \ne 0$) có các nghiệm dạng $x_0 - \beta; x_0 - \alpha; x_0 + \alpha; x_0 + \beta$ ($\alpha \ne \beta$) thì đồ thị hàm số $y = f(x)$ có trục đối xứng là đường thẳng $x = x_0$.*

**Lời giải.** Ta viết $f(x) = a((x - x_0)^2 - \alpha^2)((x - x_0)^2 - \beta^2) = a(x - x_0)^4 - a(\alpha^2 + \beta^2)(x - x_0)^2 + a\alpha^2\beta^2$. Suy ra $f'(x) = 4a(x - x_0)^3 - 2a(\alpha^2 + \beta^2)(x - x_0)$, $f'''(x) = 24a(x - x_0)$. Hệ $\begin{cases} f'(x) = 0 \\ f'''(x) = 0 \end{cases} \Leftrightarrow x = x_0$. Vậy $x = x_0$ là trục đối xứng của đồ thị. $\square$

*Nhận xét.* Điều kiện cần để đa thức bậc chẵn dương có các nghiệm lập thành cấp số cộng là đồ thị của nó có trục đối xứng.

---

**Thí dụ 4.** *Chứng minh rằng nếu phương trình $f(x) = ax^5 + bx^4 + cx^3 + dx^2 + ex + f = 0$ ($a \ne 0$) có các nghiệm dạng $x_0 - \beta; x_0 - \alpha; x_0; x_0 + \alpha; x_0 + \beta$ ($\alpha \ne \beta$) thì đồ thị hàm số $y = f(x)$ có tâm đối xứng là điểm $I(x_0; 0)$.*

**Lời giải.** Ta có $f(x) = a((x - x_0)^2 - \alpha^2)((x - x_0)^2 - \beta^2)(x - x_0)$. Xét hệ $\begin{cases} f''(x) = 0 \\ f^{(4)}(x) = 0 \end{cases} \Leftrightarrow x = x_0$. Suy ra $I(x_0; 0)$ là tâm đối xứng của đồ thị. $\square$

*Nhận xét.* Điều kiện cần để đa thức bậc lẻ ($> 1$) có các nghiệm lập thành cấp số cộng là đồ thị có tâm đối xứng thuộc trục $Ox$.

---

**Thí dụ 5.** *Tìm $m$ để phương trình $f(x) = x^5 - mx^4 - 2mx^3 + 2m^2x^2 + 9x - 45 = 0$ có $5$ nghiệm phân biệt lập thành cấp số cộng.*

**Lời giải.**
- *Điều kiện cần:* Ta có $f''(x) = 20x^3 - 12mx^2 - 12mx + 4m^2$, $f^{(4)}(x) = 120x - 24m$. Xét hệ $\begin{cases} f''(x) = 0 \\ f^{(4)}(x) = 0 \end{cases} \Leftrightarrow \begin{cases} f''(x) = 0 \\ x = \dfrac{m}{5} \end{cases} \Rightarrow \left[\begin{aligned} m &= 0 \\ m &= 5. \end{aligned}\right.$
- *Điều kiện đủ:*
  - Với $m = 0$: PT trở thành $x^5 + 9x - 45 = 0$ có nghiệm duy nhất (hoặc tâm đối xứng $I(0; -45) \notin Ox$), không thỏa mãn.
  - Với $m = 5$: PT $x^5 - 5x^4 - 10x^3 + 50x^2 + 9x - 45 = 0$ có tập nghiệm $\{-3; -1; 1; 3; 5\}$ lập thành cấp số cộng. Vậy $m = 5$. $\square$

---

*Thông báo trên trang 31:* Đón đọc ấn phẩm mới **Tạp chí Toán học và Tuổi trẻ Số Đặc biệt tháng 10 năm 2011** chào mừng năm học mới 2011–2012 với 12 chuyên mục dành cho học sinh và giáo viên phổ thông.
