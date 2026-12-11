---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp Đúng hay sai? (số 553) & Đáp án nào?"
slug: "14-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Trần Đức Phương"
issue: 557
month: 11
year: 2023
magazine_pages: "47, 43"
lang: vi
permalink: /thtt/557/14-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/557/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## GIẢI ĐÁP: ĐÚNG HAY SAI?

*(Đề đăng trên TH&TT số 553, tháng 7 năm 2023)*

### Phân tích sai lầm

Nếu $(x - 1)(x - a)(x^2 + x + b) \ge 0, \forall x \in \mathbb{R}$ thì $(0 - 1)(0 - a)(0^2 + 0 + b) \ge 0$ hay $a \cdot b \ge 0$, do đó kết quả của Tùng sai.

Khi $x = 1, x = a$ đều là nghiệm của tam thức bậc hai $x^2 + x + b$ thì chưa chắc $(x - 1)(x - a)(x^2 + x + b) \ge 0, \forall x \in \mathbb{R}$. Chẳng hạn, với $\begin{cases} a = 1 \\ b = -2 \end{cases}$ thì $x = 1, x = a$ đều là nghiệm của tam thức bậc hai $x^2 + x + b$, tuy nhiên lúc này $(x - 1)(x - a)(x^2 + x + b) = (x - 1)^3(x + 2) < 0$ khi $x \in (-2; 1)$.

### Lời giải đúng

**Cách 1.** Xét $f(x) = (x - 1)(x - a)(x^2 + x + b)$ với $x \in \mathbb{R}$. Ta xét hai trường hợp sau đây:

- **TH1:** $\begin{cases} (x - 1)(x - a) \ge 0, \forall x \in \mathbb{R} \\ x^2 + x + b \ge 0, \forall x \in \mathbb{R} \end{cases} \Leftrightarrow \begin{cases} a = 1 \\ 1 - 4b \le 0 \end{cases} \Leftrightarrow \begin{cases} a = 1 \\ b \ge \dfrac{1}{4}. \end{cases}$

Do đó $a \cdot b \ge \dfrac{1}{4}$. Với $a = 1, b = \dfrac{1}{4}$ thì $(x - 1)(x - a)(x^2 + x + b) = (x - 1)^2\left(x + \dfrac{1}{2}\right)^2 \ge 0, \forall x \in \mathbb{R}$.

- **TH2:** $(x - 1)(x - a)$ đồng nhất với tam thức bậc hai $x^2 + x + b$, tức là $\begin{cases} -a - 1 = 1 \\ a = b \end{cases} \Leftrightarrow \begin{cases} a = -2 \\ b = -2. \end{cases}$ Dẫn tới $a \cdot b = 4$.

Vậy GTNN của $a \cdot b$ bằng $\dfrac{1}{4}$. Chọn đáp án C.

**Cách 2.** Xét $f(x) = (x - 1)(x - a)(x^2 + x + b), x \in \mathbb{R}$. Ta có:
$$f'(x) = (x - a)(x^2 + x + b) + (x - 1)(x^2 + x + b) + (x - 1)(x - a)(2x + 1), \quad \forall x \in \mathbb{R}.$$

Vì $(x - 1)(x - a)(x^2 + x + b) \ge 0, \forall x \in \mathbb{R}$ nên $f(x) \ge f(1), f(x) \ge f(a), \forall x \in \mathbb{R}$ suy ra:
$$\begin{cases} f'(1) = 0 \\ f'(a) = 0 \end{cases} \Leftrightarrow \begin{cases} (1 - a)(2 + b) = 0 \\ (a - 1)(a^2 + a + b) = 0. \end{cases}$$

- Nếu $a = 1$ thì $f(x) = (x - 1)^2(x^2 + x + b)$ nên $f(x) \ge 0, \forall x \in \mathbb{R}$ khi $x^2 + x + b \ge 0, \forall x \in \mathbb{R}$ hay $1 - 4b \le 0 \Leftrightarrow b \ge \dfrac{1}{4}$. Lúc này $a \cdot b \ge \dfrac{1}{4}$.
- Nếu $a \ne 1$ thì $\begin{cases} 2 + b = 0 \\ a^2 + a + b = 0 \end{cases} \Leftrightarrow \begin{cases} a^2 + a - 2 = 0 \\ b = -2 \end{cases} \Leftrightarrow \begin{cases} a = -2 \text{ (do } a \ne 1\text{)} \\ b = -2. \end{cases}$ Suy ra $a \cdot b = 4$.

Vậy GTNN của $a \cdot b$ bằng $\dfrac{1}{4}$. Chọn đáp án C.

*Nhận xét (KIHIVI):* Khi khẳng định lời giải sai, các bạn cần chỉ rõ sai ở đâu (và có thể nêu ví dụ minh họa). Có 4 bạn ở Hà Tĩnh và Thừa Thiên Huế có lời giải đúng.

---

## ĐÁP ÁN NÀO?

**Bài toán.** *Tìm $m$ để đồ thị hàm số*
$$y = x^3 - 3mx^2 + 2m(m - 4)x + 9m^2 - m$$
*cắt trục hoành tại ba điểm phân biệt có hoành độ lập thành một cấp số nhân.*

**Một học sinh đã giải bài toán như sau:**

Phương trình hoành độ giao điểm là
$$x^3 - 3mx^2 + 2m(m - 4)x + 9m^2 - m = 0 \quad (1).$$

Giả sử phương trình (1) có ba nghiệm phân biệt $x_1, x_2, x_3$. Khi đó $x_1 x_2 x_3 = -9m^2 + m$. Mà $x_1 x_3 = x_2^2$. Suy ra:
$$x_2^3 = -9m^2 + m \Rightarrow x_2 = \sqrt[3]{-9m^2 + m}.$$

Do $x_2$ là nghiệm của phương trình (1), ta có:
$$(\sqrt[3]{-9m^2 + m})^3 - 3m(\sqrt[3]{-9m^2 + m})^2 + 2m(m - 4)\sqrt[3]{-9m^2 + m} + 9m^2 - m = 0$$
$$\Leftrightarrow -m\sqrt[3]{-9m^2 + m}\left[3\sqrt[3]{-9m^2 + m} - 2(m - 4)\right] = 0.$$

- $m = 0$.
- $\sqrt[3]{-9m^2 + m} = 0 \Leftrightarrow -9m^2 + m = 0 \Leftrightarrow \left[\begin{array}{l} m = 0 \\ m = \dfrac{1}{9}. \end{array}\right.$
- $3\sqrt[3]{-9m^2 + m} = 2(m - 4) \Leftrightarrow 8m^3 + 147m^2 + 357m - 512 = 0 \Leftrightarrow \left[\begin{array}{l} m = 1 \\ m = \dfrac{-155 \pm 3\sqrt{849}}{16}. \end{array}\right.$

Thử lại: Với $m = 0$, phương trình (1) có một nghiệm (loại). Với $m = 1$, phương trình (1) có ba nghiệm phân biệt (thỏa mãn). Với $m = \dfrac{1}{9}$, phương trình (1) có ba nghiệm phân biệt (thỏa mãn). Với $m = \dfrac{-155 + 3\sqrt{849}}{16}$, phương trình (1) có một nghiệm (loại). Với $m = \dfrac{-155 - 3\sqrt{849}}{16}$, phương trình (1) có ba nghiệm phân biệt (thỏa mãn).

Vậy $m = 1$; $m = \dfrac{1}{9}$; $m = \dfrac{-155 - 3\sqrt{849}}{16}$.

**Theo em lời giải trên có đúng không?**

*Trần Đức Phương (GV THPT Giao Thủy, Nam Định)*
