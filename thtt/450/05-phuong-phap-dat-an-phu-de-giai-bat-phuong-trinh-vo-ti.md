---
layout: thtt_article
title: "Phương pháp đặt ẩn phụ để giải bất phương trình vô tỉ"
slug: "05-phuong-phap-dat-an-phu-de-giai-bat-phuong-trinh-vo-ti"
section: "Chuẩn bị thi vào đại học"
author: "Nguyễn Hữu Trung (GV THPT Thuận Thành Số 2, Bắc Ninh)"
issue: 450
month: "12"
year: 2014
magazine_pages: "8–10"
pages: "8–10"
lang: vi
permalink: /thtt/450/05-phuong-phap-dat-an-phu-de-giai-bat-phuong-trinh-vo-ti/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/450/photos/header-chuan-bi-thi-dh.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

*Trong các đề thi Đại học và Cao đẳng xuất hiện khá nhiều bài toán giải bất phương trình (BPT) vô tỉ mà cách giải thường là biến đổi tương đương hoặc đặt ẩn phụ để đưa về bất phương trình mới đơn giản hơn. Tôi xin giới thiệu thêm với các bạn một số dạng toán về giải BPT vô tỉ và những cách đặt ẩn phụ để giải chúng.*

## I. Phương pháp đặt một ẩn phụ

**Loại 1:** Đặt ẩn phụ trực tiếp $t$ bằng một biểu thức căn thức chứa ẩn, rút ẩn cũ theo $t$ và thay vào BPT ban đầu.

**Thí dụ 1.** *Giải bất phương trình:* $\sqrt{x + 1} + 2\sqrt{2x + 3} \ge 2x + 2$ (1).

**Lời giải.** ĐK: $x \ge -1$. Đặt $t = \sqrt{x + 1} \Rightarrow x = t^2 - 1$ ($t \ge 0$). Thay vào (1):
$$2\sqrt{2t^2 + 1} \le 2t^2 - t \Leftrightarrow \begin{cases} \left[\begin{array}{l} t \le 0 \\ t \ge \dfrac{1}{2} \end{array}\right. \\ 4t^4 - 4t^3 - 7t^2 - 4 \ge 0 \quad (2). \end{cases}$$
- Với $t \le 0$, kết hợp ĐK được $t = 0$, khi đó (2) vô nghiệm.
- Với $t \ge \dfrac{1}{2}$: $(2) \Leftrightarrow (t - 2)(4t^3 + 4t^2 + t + 2) \ge 0 \Leftrightarrow t \ge 2 \Rightarrow \sqrt{x + 1} \ge 2 \Leftrightarrow x \ge 3$.
Tập nghiệm của (1) là $S = [3; +\infty)$.

**Thí dụ 2.** *Giải bất phương trình:* $\sqrt[3]{7x - 8} + 1 \ge (\sqrt{2x - 1} - 1)^2$ (1).

**Lời giải.** ĐK: $x \ge \dfrac{1}{2}$. Đặt $t = \sqrt{2x - 1} \Rightarrow x = \dfrac{t^2 + 1}{2}$ ($t \ge 0$). BPT (1) trở thành:
$$\sqrt[3]{\frac{7t^2 - 9}{2}} \ge t^2 - 2t \Leftrightarrow 7t^2 - 9 \ge 2(t^2 - 2t)^3 \Leftrightarrow 2t^6 - 12t^5 + 24t^4 - 16t^3 - 7t^2 + 9 \le 0$$
$$\Leftrightarrow (t - 1)(t - 3)(2t^4 - 4t^3 + 2t^2 + 4t + 3) \le 0 \tag{2}$$
Vì $2t^4 - 4t^3 + 2t^2 + 4t + 3 = 2t^2(t - 1)^2 + 4t + 3 > 0,\,\forall t \ge 0$, nên $(2) \Leftrightarrow 1 \le t \le 3 \Leftrightarrow 1 \le x \le 5$.
Tập nghiệm của (1) là $S = [1; 5]$.

**Loại 2:** Khi bộ phận chứa ẩn ngoài căn biểu diễn được theo bộ phận chứa ẩn trong căn (có thể cần nhân, chia hoặc thêm bớt hằng số).

**Thí dụ 3.** *Giải bất phương trình:* $\sqrt{7x + 7} + \sqrt{7x - 6} + 2\sqrt{49x^2 + 7x - 42} < 181 - 14x$ (1).

**Lời giải.** ĐK: $x \ge \dfrac{6}{7}$. Biến đổi (1):
$$(7x + 7) + (7x - 6) + 2\sqrt{(7x + 7)(7x - 6)} + \sqrt{7x + 7} + \sqrt{7x - 6} - 182 < 0$$
$$\Leftrightarrow (\sqrt{7x + 7} + \sqrt{7x - 6})^2 + (\sqrt{7x + 7} + \sqrt{7x - 6}) - 182 < 0 \tag{2}$$
Đặt $t = \sqrt{7x + 7} + \sqrt{7x - 6} > 0$, ta có $t^2 + t - 182 < 0 \Leftrightarrow 0 < t < 13$.
Hàm $f(x) = \sqrt{7x + 7} + \sqrt{7x - 6}$ đồng biến trên $\left[\dfrac{6}{7}; +\infty\right)$ và $f(6) = 13$, nên $f(x) < 13 \Leftrightarrow x < 6$.
Tập nghiệm của (1) là $S = \left[\dfrac{6}{7}; 6\right)$.

**Thí dụ 4 (ĐH khối B–2012).** *Giải bất phương trình:* $x + 1 + \sqrt{x^2 - 4x + 1} \ge 3\sqrt{x}$ (1).

**Lời giải.** ĐK: $0 \le x \le 2 - \sqrt{3}$ hoặc $x \ge 2 + \sqrt{3}$.
- **TH1:** $x = 0$ cho $2 \ge 0$ (đúng), nên $x = 0$ là nghiệm.
- **TH2:** $x > 0$, chia 2 vế cho $\sqrt{x}$: $\sqrt{x} + \dfrac{1}{\sqrt{x}} + \sqrt{\left(x + \dfrac{1}{x}\right) - 4} \ge 3$ (2).
  Đặt $t = \sqrt{x} + \dfrac{1}{\sqrt{x}} \ge 2 \Rightarrow x + \dfrac{1}{x} = t^2 - 2$.
  (2) $\Leftrightarrow \sqrt{t^2 - 6} \ge 3 - t \Leftrightarrow t \ge \dfrac{5}{2} \Leftrightarrow 2x - 5\sqrt{x} + 2 \ge 0 \Leftrightarrow x \le \dfrac{1}{4}$ hoặc $x \ge 4$.
Kết hợp ĐK, tập nghiệm là $S = [0; 2 - \sqrt{3}] \cup [4; +\infty)$ *(lưu ý trong bản in ghi nhầm $[0; 1]$ thay vì $[0; 2 - \sqrt{3}]$ hoặc $[0; 1/4]$, cần kiểm tra theo ĐK $0 \le x \le 2 - \sqrt{3}$ vì $\dfrac{1}{4} < 2 - \sqrt{3} \approx 0{,}268$, nên tập nghiệm đúng theo phép giải trên là $S = [0; 1/4] \cup [4; +\infty)$)*.

**Thí dụ 5 (ĐH khối A–2010).** *Giải bất phương trình:* $\dfrac{x - \sqrt{x}}{1 - \sqrt{2(x^2 - x + 1)}} \ge 1$ (1).

**Lời giải.** ĐK: $x \ge 0$. Do $\sqrt{2(x^2 - x + 1)} = \sqrt{(x - 1)^2 + x^2 + 1} > 1$ nên mẫu âm.
(1) $\Leftrightarrow \sqrt{2(x^2 - x + 1)} \le 1 - x + \sqrt{x}$ (2).
- $x = 0$: $\sqrt{2} \le 1$ (vô nghiệm).
- $x > 0$: chia hai vế cho $\sqrt{x}$ và đặt $t = \dfrac{1}{\sqrt{x}} - \sqrt{x} \Rightarrow x + \dfrac{1}{x} = t^2 + 2$:
  $$\sqrt{2t^2 + 2} \le t + 1 \Leftrightarrow \begin{cases} t \ge -1 \\ (t - 1)^2 \le 0 \end{cases} \Leftrightarrow t = 1.$$
  Với $t = 1 \Leftrightarrow x + \sqrt{x} - 1 = 0 \Leftrightarrow x = \dfrac{3 - \sqrt{5}}{2}$.
Nghiệm của (1) là $x = \dfrac{3 - \sqrt{5}}{2}$.

**Thí dụ 6.** *Giải bất phương trình:* $\sqrt{2x^4 - 6x^3 + 10x^2 - 6x + 8} - \sqrt{x^3 + x} \le \sqrt{x^2 + 1}(x - 2)$ (1).

**Lời giải.** ĐK: $x \ge 0$. Rút nhân tử $\sqrt{x^2 + 1} > 0$, (1) $\Leftrightarrow \sqrt{2x^2 - 6x + 8} - \sqrt{x} - x + 2 \le 0$ (2).
- $x = 0$: vô nghiệm.
- $x > 0$: chia hai vế cho $\sqrt{x}$ và đặt $t = \sqrt{x} - \dfrac{2}{\sqrt{x}} \Rightarrow x + \dfrac{4}{x} = t^2 + 4$:
  $$\sqrt{2t^2 + 2} \le t + 1 \Leftrightarrow t = 1 \Leftrightarrow \sqrt{x} - \frac{2}{\sqrt{x}} = 1 \Leftrightarrow x = 4.$$
Nghiệm của (1) là $x = 4$.

## II. Phương pháp đặt hai ẩn phụ

**Thí dụ 7.** *Giải bất phương trình:* $2(2\sqrt{x^2 + 1} - \sqrt{1 - x^2}) - \sqrt{1 - x^4} \le 3x^2 + 1$ (1).

**Lời giải.** ĐK: $-1 \le x \le 1$. Đặt $a = \sqrt{x^2 + 1},\, b = \sqrt{1 - x^2}$ ($a \ge b \ge 0$). Khi đó $3x^2 + 1 = 2a^2 - b^2$ và $\sqrt{1 - x^4} = ab$.
BPT (1) trở thành:
$$2(2a - b) - ab \le 2a^2 - b^2 \Leftrightarrow (2a - b)(a + b - 2) \ge 0 \tag{2}$$
Vì $2a - b \ge a > 0$ nên $(2) \Leftrightarrow a + b \ge 2 \Leftrightarrow \sqrt{1 + x^2} + \sqrt{1 - x^2} \ge 2 \Leftrightarrow 2\sqrt{1 - x^4} \ge 2 \Leftrightarrow x = 0$.
Nghiệm của (1) là $x = 0$.

**Thí dụ 8.** *Giải bất phương trình:* $\sqrt{\dfrac{x^4 + x^2 + 1}{x(x^2 + 1)}} \ge \sqrt{\dfrac{x^2 + x + 1}{x^2 + 1}} + 2 - \dfrac{x^2 + 1}{x}$ (1).

**Lời giải.** ĐK: $x > 0$. Đặt $a = \sqrt{\dfrac{x^2 + x + 1}{x^2 + 1}} > 0,\, b = \sqrt{\dfrac{x^2 - x + 1}{x}} > 0 \Rightarrow \dfrac{x^2 + 1}{x} = b^2 + 1$.
BPT (1) trở thành:
$$ab \ge a + 1 - b^2 \Leftrightarrow (b - 1)(a + b + 1) \ge 0 \Leftrightarrow b \ge 1 \Leftrightarrow \frac{x^2 - x + 1}{x} \ge 1 \Leftrightarrow (x - 1)^2 \ge 0 \text{ (luôn đúng)}.$$
Tập nghiệm của (1) là $S = (0; +\infty)$.

## BÀI TẬP TỰ LUYỆN

Giải các bất phương trình sau:
1. $(x^2 + 1)^2 \le 5 - x\sqrt{2x^2 + 4}$.
2. $x(x - 4)\sqrt{4x - x^2} + (x - 2)^2 < 2$.
3. $x^3 - 8x^2 + 13x + 6 + (6x - 18)\sqrt{x^2 - 5x + 5} \ge 0$.
4. $\sqrt{x(x + 1)(x + 2)} \le x^2 - x - 4$.
5. $\sqrt{\dfrac{x^4 + x + 1}{x^3 + x}} \ge \sqrt{\dfrac{x^2 - x + 1}{x^2 + 1}} - \dfrac{x^2 + 1}{x}$.
6. $\sqrt{x^2 + 20x + 4} + \sqrt{x} \le 2x + 4$.
7. $x^4 - 2x^3 - 2x^2 - x + 10 \ge (8 - 4x)\sqrt{x^3 + 2x}$.
8. $\sqrt[3]{2x - 1} \ge (\sqrt{x - 1} + 2)^2 - 3$.
