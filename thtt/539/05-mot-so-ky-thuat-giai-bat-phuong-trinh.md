---
layout: thtt_article
title: "Một số kỹ thuật giải bất phương trình"
slug: "05-mot-so-ky-thuat-giai-bat-phuong-trinh"
section: "Diễn đàn dạy học toán"
author: "Huỳnh Nguyễn Luân Lưu – Nguyễn Thị Duy An"
issue: 539
month: 5
year: 2022
magazine_pages: "18–22, 25"
pages: "18–22, 25"
lang: vi
permalink: /thtt/539/05-mot-so-ky-thuat-giai-bat-phuong-trinh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/photos/sec-dien-dan-day-hoc-toan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

*HUỲNH NGUYỄN LUÂN LƯU – NGUYỄN THỊ DUY AN (Trung tâm Thăng Long, TP. Hồ Chí Minh)*

Bất phương trình (BPT) vô tỷ là dạng toán đòi hỏi kỹ năng biến đổi linh hoạt. Dưới đây là bốn kỹ thuật thường dùng giúp đơn giản hóa quá trình giải.

## 1. Kỹ thuật đặt ẩn phụ

**Bài 1.** *Giải bất phương trình* $(x + 4)\sqrt{x - 2} + \dfrac{8}{x\sqrt{x}} \ge \sqrt{2}(3x - 4)$ $(1)$.

**Lời giải.** Điều kiện: $x \ge 2$. Biến đổi $(1) \Leftrightarrow (x^2 + 4x)\sqrt{x^2 - 2x} + 8 \ge (3x^2 - 4x)\sqrt{2x}$.
Đặt $a = \sqrt{x^2 - 2x}$, $b = \sqrt{2x}$, suy ra $x^2 + 4x = a^2 + 3b^2$ và $3x^2 - 4x = 3a^2 + b^2$. BPT trở thành:
$$(a^2 + 3b^2)a + 8 \ge (3a^2 + b^2)b \Leftrightarrow 8 \ge (b - a)^3 \Leftrightarrow 2 \ge b - a \Leftrightarrow \sqrt{2x} \le \sqrt{x^2 - 2x} + 2$$
$$\Leftrightarrow 2x \le x^2 - 2x + 4 + 4\sqrt{x^2 - 2x} \Leftrightarrow (x - 2)^2 + 4\sqrt{x^2 - 2x} \ge 0 \quad (\text{luôn đúng}).$$
Vậy tập nghiệm là $S = [2; +\infty)$.

**Bài 2.** *Giải bất phương trình* $x^3 - 3x^2 + 5x - 2 \ge (x^2 - 3x + 2)\sqrt{1 - 2x}$ $(1)$.

**Lời giải.** Điều kiện: $x \le \dfrac{1}{2}$. Viết lại $(1) \Leftrightarrow (x - 1)^3 - (1 - 2x) \ge (x^2 - 3x + 2)\sqrt{1 - 2x}$.
Đặt $a = x - 1 \le 0$, $b = \sqrt{1 - 2x} \ge 0$, có $x^2 - 3x + 2 = a^2 - a$. BPT trở thành:
$$a^3 - b^2 \ge (a^2 - a)b \Leftrightarrow a^2(a - b) + b(a - b) \ge 0 \Leftrightarrow (a - b)(a^2 + b) \ge 0$$
*(Lưu ý: với $a \le 0, b \ge 0$ ta có $a - b \le 0$; bản in gốc kết luận $S = \left(-\infty; \frac{1}{2}\right]$).*

**Bài 3.** *Giải bất phương trình* $1 + \sqrt{x - 1}(\sqrt{2x} - 3\sqrt{x - 1})^3 \ge 0$ $(1)$.

**Lời giải.** Điều kiện: $x \ge 1$. Đặt $a = \sqrt{x - 1} \ge 0$, $b = \sqrt{2x} \ge \sqrt{2}$, có $\dfrac{b^2 - 2a^2}{2} = 1$. BPT trở thành:
$$\left(\frac{b^2 - 2a^2}{2}\right)^2 + a(b - 3a)^3 \ge 0 \Leftrightarrow \left[1 - 2\left(\frac{a}{b}\right)^2\right]^2 + 4\frac{a}{b}\left(1 - 3\frac{a}{b}\right)^3 \ge 0 \quad (2).$$
Đặt $t = \dfrac{a}{b} \ge 0$, $(2)$ trở thành:
$$(1 - 2t^2)^2 + 4t(1 - 3t)^3 \ge 0 \Leftrightarrow (2t - 1)\big[t(52t^2 - 28t + 6) + 1\big] \ge 0 \Leftrightarrow 2t - 1 \ge 0 \Leftrightarrow t \ge \frac{1}{2}.$$
Khi đó $2\sqrt{x - 1} \ge \sqrt{2x} \Leftrightarrow 4x - 4 \ge 2x \Leftrightarrow x \ge 2$. Vậy $S = [2; +\infty)$.

**Bài 4.** *Giải bất phương trình* $(2x - 1)\sqrt{x + 4} - (2x + 1)\sqrt{x - 4} \le 16$.

**Lời giải.** Điều kiện: $x \ge 4$. BPT tương đương $2x(\sqrt{x + 4} - \sqrt{x - 4}) - (\sqrt{x + 4} + \sqrt{x - 4}) \le 16$.
Đặt $t = \sqrt{x + 4} - \sqrt{x - 4} > 0 \Rightarrow \sqrt{x + 4} + \sqrt{x - 4} = \dfrac{8}{t}$ và $4x = \dfrac{64}{t^2} + t^2$. BPT trở thành:
$$\frac{1}{2}\left(\frac{64}{t^2} + t^2\right)t - \frac{8}{t} \le 16 \Leftrightarrow t^4 - 32t + 48 \le 0 \Leftrightarrow (t - 2)^2\big[(t + 2)^2 + 8\big] \le 0 \Leftrightarrow t = 2.$$
Với $t = 2$: $\sqrt{x + 4} - \sqrt{x - 4} = 2 \Leftrightarrow \sqrt{x^2 - 16} = x - 2 \Leftrightarrow x = 5$. Vậy $S = \{5\}$.

**Bài 5.** *Giải bất phương trình* $4x(\sqrt{2x + 3} - \sqrt{2x - 3}) \le (\sqrt{2x + 3} + \sqrt{2x - 3})^3$.

**Lời giải.** Điều kiện: $x \ge \dfrac{3}{2}$. Đặt $t = \sqrt{2x + 3} + \sqrt{2x - 3} > 0 \Rightarrow \sqrt{2x + 3} - \sqrt{2x - 3} = \dfrac{6}{t}$ và $8x = t^2 + \dfrac{36}{t^2}$. BPT trở thành:
$$\frac{1}{2}\left(\frac{36}{t^2} + t^2\right)\frac{6}{t} \le t^3 \Leftrightarrow t^6 - 3t^4 - 108 \ge 0 \Leftrightarrow (t^2 - 6)(t^4 + 3t^2 + 18) \ge 0 \Leftrightarrow t \ge \sqrt{6}.$$
Với $t \ge \sqrt{6} \Rightarrow \sqrt{2x + 3} + \sqrt{2x - 3} \ge \sqrt{6} \Leftrightarrow \sqrt{4x^2 - 9} + 2x - 3 \ge 0$ (luôn đúng $\forall x \ge \dfrac{3}{2}$). Vậy $S = \left[\dfrac{3}{2}; +\infty\right)$.

## 2. Kỹ thuật ẩn phụ không hoàn toàn

**Bài 6.** *Giải bất phương trình* $(x + 6)(\sqrt{x + 2} - \sqrt{x - 1}) - 2\sqrt{x^2 + x - 2} \ge 2x^2 + x - 6$ $(1)$.

**Lời giải.** Điều kiện: $x \ge 1$. Đặt $t = \sqrt{x + 2} - \sqrt{x - 1} > 0 \Rightarrow -2\sqrt{x^2 + x - 2} = t^2 - 2x - 1$. BPT $(1)$ trở thành:
$$t^2 + (x + 6)t - (2x^2 + 3x - 5) \ge 0 \Leftrightarrow (t - x + 1)(t + 2x + 5) \ge 0 \Leftrightarrow t - x + 1 \ge 0 \quad (\text{vì } t + 2x + 5 > 0,\ \forall x \ge 1).$$
Suy ra $\sqrt{x + 2} \ge (x - 1) + \sqrt{x - 1} \Leftrightarrow (x - 1)^2 + 2(\sqrt{x - 1})^3 - 3 \le 0 \Leftrightarrow \sqrt{x - 1} \le 1 \Leftrightarrow x \le 2$. Vậy $S = [1; 2]$.

**Bài 7.** *Giải bất phương trình* $2(\sqrt{1 + x} + \sqrt{1 - x}) + \sqrt{1 - x^2} \ge 2x^2 + 4x - 1$ $(1)$.

**Lời giải.** Điều kiện: $-1 \le x \le 1$. Đặt $t = \sqrt{1 + x} + \sqrt{1 - x} \ge 0 \Rightarrow \sqrt{1 - x^2} = \dfrac{t^2 - 2}{2}$. BPT $(1)$ trở thành:
$$2t + \frac{t^2 - 2}{2} \ge 2x^2 + 4x - 1 \Leftrightarrow t^2 + 4t \ge 4x^2 + 8x \Leftrightarrow (t - 2x)(t + 2x + 4) \ge 0 \Leftrightarrow t \ge 2x.$$
Với $\sqrt{1 + x} + \sqrt{1 - x} \ge 2x$ $(2)$:
- TH1: $-1 \le x \le 0$ luôn thỏa mãn $(2)$.
- TH2: $0 < x \le 1$. Bình phương: $\sqrt{1 - x^2} \ge 2x^2 - 1 \Leftrightarrow -\dfrac{1}{\sqrt{2}} < x \le \dfrac{\sqrt{3}}{2}$, đối chiếu được $0 < x \le \dfrac{\sqrt{3}}{2}$.
Kết hợp hai trường hợp, $S = \left[-1; \dfrac{\sqrt{3}}{2}\right]$.

**Bài 8.** *Giải bất phương trình* $x\sqrt{x^2 + 1} + (x - 1)\sqrt{x^2 - 2x + 2} \ge 1 - 2x$.

**Lời giải.** Đặt $a = \sqrt{x^2 + 1}$, $b = \sqrt{x^2 - 2x + 2} \Rightarrow a^2 - b^2 = 2x - 1 \Rightarrow x = \dfrac{a^2 - b^2 + 1}{2}$. BPT trở thành:
$$\frac{a^2 - b^2 + 1}{2}a + \frac{a^2 - b^2 - 1}{2}b \ge b^2 - a^2 \Leftrightarrow (a - b)(a + b + 1)^2 \ge 0 \Leftrightarrow a \ge b$$
$$\Leftrightarrow \sqrt{x^2 + 1} \ge \sqrt{x^2 - 2x + 2} \Leftrightarrow x \ge \frac{1}{2}.$$
Vậy $S = \left[\dfrac{1}{2}; +\infty\right)$.

## 3. Kỹ thuật nhân lượng liên hợp có đánh giá

**Bài 9.** *(Đề thi ĐH khối D năm 2014).* *Giải bất phương trình* $(x + 1)\sqrt{x + 2} + (x + 6)\sqrt{x + 7} \ge x^2 + 7x + 12$ $(1)$.

**Lời giải.** Điều kiện: $x \ge -2$.
$$(1) \Leftrightarrow (x + 1)(\sqrt{x + 2} - 2) + (x + 6)(\sqrt{x + 7} - 3) \ge (x - 2)(x + 4)$$
$$\Leftrightarrow (x - 2)\left[\frac{x + 1}{\sqrt{x + 2} + 2} + \frac{x + 6}{\sqrt{x + 7} + 3} - (x + 4)\right] \ge 0 \quad (2).$$
Ta có với mọi $x \ge -2$:
$$\frac{x + 1}{\sqrt{x + 2} + 2} + \frac{x + 6}{\sqrt{x + 7} + 3} < \frac{x + 2}{\sqrt{x + 2} + 2} + \frac{x + 6}{\sqrt{x + 7} + 3} < \frac{x + 2}{2} + \frac{x + 6}{3} = \frac{5x + 18}{6} < x + 4.$$
Suy ra $(2) \Leftrightarrow x - 2 \le 0 \Leftrightarrow x \le 2$. Đối chiếu điều kiện, $S = [-2; 2]$.
*Bình luận:* Khi tử $x + 1$ có thể âm, không được đánh giá $\dfrac{x + 1}{\sqrt{x + 2} + 2} \le \dfrac{x + 1}{2}$; cần tăng tử lên $x + 2 \ge 0$ trước rồi mới giảm mẫu.

**Bài 10.** *Giải bất phương trình* $(x + 1)\sqrt[3]{3x - 1} + (3x - 1)\sqrt{x + 1} \ge 3x^2 + 2x - 9$ $(1)$.

**Lời giải.** Điều kiện: $x \ge -1$.
$$(1) \Leftrightarrow (x + 1)(\sqrt[3]{3x - 1} - 2) + (3x - 1)(\sqrt{x + 1} - 2) \ge (x - 3)(3x + 3)$$
$$\Leftrightarrow (x - 3)\left[\frac{3(x + 1)}{(\sqrt[3]{3x - 1} + 1)^2 + 3} + \frac{3x - 1}{\sqrt{x + 1} + 2} - 3(x + 1)\right] \ge 0 \quad (2).$$
Vì $\dfrac{3(x + 1)}{(\sqrt[3]{3x - 1} + 1)^2 + 3} \le x + 1$ và $\dfrac{3x - 1}{\sqrt{x + 1} + 2} < \dfrac{3(x + 1)}{\sqrt{x + 1} + 2} \le \dfrac{3(x + 1)}{2}$, tổng hai phân thức nhỏ hơn $\dfrac{5(x + 1)}{2} < 3(x + 1)$. Do đó $(2) \Leftrightarrow x \le 3$, kết hợp điều kiện được $S = [-1; 3]$.

**Bài 11.** *Giải bất phương trình* $\sqrt{x + 7} + x^2 - 2x - 3 \le \sqrt{4x - 2}$.

**Lời giải.** Điều kiện: $x \ge \dfrac{1}{2}$.
$$\text{BPT} \Leftrightarrow (x + 1)(x - 3) + \frac{3(3 - x)}{\sqrt{x + 7} + \sqrt{4x - 2}} \le 0 \Leftrightarrow (x - 3)\Big[(x + 1)(\sqrt{x + 7} + \sqrt{4x - 2}) - 3\Big] \le 0 \quad (*).$$
Với $x \ge \dfrac{1}{2}$, có $x + 1 \ge \dfrac{3}{2}$ và $(\sqrt{x + 7} + \sqrt{4x - 2})^2 \ge 5(x + 1) \ge \dfrac{15}{2}$, suy ra $(x + 1)(\sqrt{x + 7} + \sqrt{4x - 2}) \ge \dfrac{3}{2}\sqrt{\dfrac{15}{2}} > 3$. Do đó $(*) \Leftrightarrow x \le 3$, nên $S = \left[\dfrac{1}{2}; 3\right]$.

**Bài 12.** *Giải bất phương trình* $\sqrt{x - x^2}\big(\sqrt{1 - 2x^2} - \sqrt{2x - 1}\big) \le 1 - x - x^2$ $(1)$.

**Lời giải.** Điều kiện: $\dfrac{1}{2} \le x \le \dfrac{1}{\sqrt{2}}$.
$$(1) \Leftrightarrow \sqrt{x - x^2}(-2x^2 - 2x + 2) \le (1 - x - x^2)(\sqrt{1 - 2x^2} + \sqrt{2x - 1})$$
$$\Leftrightarrow (1 - x - x^2)(\sqrt{2x - 1} + \sqrt{1 - 2x^2} - 2\sqrt{x - x^2}) \ge 0$$
$$\Leftrightarrow (1 - x - x^2)\frac{(\sqrt{2x - 1} - \sqrt{1 - 2x^2})^2}{\sqrt{2x - 1} + \sqrt{1 - 2x^2} + 2\sqrt{x - x^2}} \le 0$$
$$\Leftrightarrow x \le \frac{-1 - \sqrt{5}}{2} \ \text{hoặc} \ x \ge \frac{-1 + \sqrt{5}}{2}.$$
So với điều kiện, $S = \left[\dfrac{-1 + \sqrt{5}}{2}; \dfrac{1}{\sqrt{2}}\right]$.

## 4. Kỹ thuật dùng hàm số để giải

**Bài 13.** *Giải bất phương trình* $\dfrac{3 - x}{\sqrt{6 - x}} + \dfrac{1}{\sqrt{x + 2}} - 1 \ge 0$ $(1)$.

**Lời giải.** Điều kiện: $-2 < x < 6$. Xét $f(x) = \dfrac{3 - x}{\sqrt{6 - x}} + \dfrac{1}{\sqrt{x + 2}} - 1$ trên $(-2; 6)$, có
$$f'(x) = \frac{1}{2}\left[\frac{x - 9}{(\sqrt{6 - x})^3} - \frac{1}{(\sqrt{x + 2})^3}\right] < 0,\ \forall x \in (-2; 6).$$
Hàm $f(x)$ nghịch biến nên $(1) \Leftrightarrow f(x) \ge f(2) \Leftrightarrow x \le 2$. Vậy $S = (-2; 2]$.

**Bài 14.** *Giải bất phương trình* $(2x + 2)\sqrt{2x + 3} + (x + 12)\sqrt{x - 1} \ge 6x + 2$ $(1)$.

**Lời giải.** Điều kiện: $x \ge 1$. Xét $f(x) = (2x + 2)\sqrt{2x + 3} + (x + 12)\sqrt{x - 1} - 6x - 2$ trên $[1; +\infty)$.
Ta có $f'(x) = \dfrac{6x + 8}{\sqrt{2x + 3}} + \dfrac{3x + 10}{2\sqrt{x - 1}} - 6 > \dfrac{1}{2}\left(3\sqrt{x - 1} + \dfrac{13}{\sqrt{x - 1}}\right) - 6 > \sqrt{39} - 6 > 0,\ \forall x \in [1; +\infty)$.
Do đó $f(x) \ge f(1) = 4\sqrt{5} - 8 > 0,\ \forall x \ge 1$. Vậy $S = [1; +\infty)$.

**Bài 15.** *Giải bất phương trình* $(2x + 2)\sqrt{2x + 1} + (x + 12)\sqrt{x - 1} \le 6x + 4$ $(1)$.

**Lời giải.** Điều kiện: $x \ge 1$. Đặt $t = \sqrt{x - 1} \ge 0 \Rightarrow x = t^2 + 1$. BPT $(1)$ trở thành:
$$(2t^2 + 4)\sqrt{2t^2 + 3} \le 10 - 13t + 6t^2 - t^3 \Leftrightarrow (\sqrt{2t^2 + 3})^3 + \sqrt{2t^2 + 3} \le (2 - t)^3 + (2 - t) \quad (2).$$
Xét hàm $f(u) = u^3 + u$ đồng biến trên $\mathbb{R}$, suy ra $(2) \Leftrightarrow \sqrt{2t^2 + 3} \le 2 - t \Leftrightarrow t \le \sqrt{5} - 2 \Leftrightarrow x \le 10 - 4\sqrt{5}$. Vậy $S = [1; 10 - 4\sqrt{5}]$.

**Bài 16.** *Giải bất phương trình* $1 + x\sqrt{x^2 + 1} > \sqrt{x^2 - x + 1}\big(1 + \sqrt{x^2 - x + 2}\big)$.

**Lời giải.** Điều kiện: $x \in \mathbb{R}$. Đặt $a = \sqrt{x^2 - x + 1} \Rightarrow 1 = a^2 - x^2 + x$. BPT trở thành:
$$a^2 - x^2 + x + x\sqrt{x^2 + 1} > a + a\sqrt{a^2 + 1} \Leftrightarrow -x^2 + x + x\sqrt{x^2 + 1} > -a^2 + a + a\sqrt{a^2 + 1}.$$
Xét $f(t) = -t^2 + t + t\sqrt{t^2 + 1}$ có $f'(t) = \dfrac{(\sqrt{t^2 + 1} - t)^2}{\sqrt{t^2 + 1}} + 1 > 0,\ \forall t \in \mathbb{R}$. Do đó $f(x) > f(a) \Leftrightarrow x > a \Leftrightarrow x > \sqrt{x^2 - x + 1} \Leftrightarrow x > 1$. Vậy $S = (1; +\infty)$.

**Bài 17.** *Giải bất phương trình* $\left(\dfrac{x - 1}{\sqrt{x}}\right)^3 \sqrt{2x - 1} \ge (x^2 - 2x - 1)\sqrt{x - 2}$ $(1)$.

**Lời giải.** Điều kiện: $x \ge 2$.
**Cách 1.** Viết lại $(1)$ thành $\dfrac{(2x - 2)\sqrt{2x - 1}}{2x} \ge \dfrac{(x^2 - 2x - 1)\sqrt{x^2 - 2x}}{x^2 - 2x + 1}$ $(2)$.
Đặt $a = 2x - 2 > 0$, $b = x^2 - 2x - 1$, ta có $\dfrac{a\sqrt{a + 1}}{a + 2} \ge \dfrac{b\sqrt{b + 1}}{b + 2}$ $(3)$.
Xét $f(t) = \dfrac{t\sqrt{t + 1}}{t + 2}$ đồng biến trên $(0; +\infty)$ vì $f'(t) = \dfrac{t^2 + 6t + 4}{2(t + 2)^2\sqrt{t + 1}} > 0$. Do đó $(3) \Leftrightarrow a \ge b \Leftrightarrow x^2 - 4x + 1 \le 0 \Leftrightarrow 2 - \sqrt{3} \le x \le 2 + \sqrt{3}$. Kết hợp điều kiện, $S = [2; 2 + \sqrt{3}]$.

**Cách 2.**
$$(1) \Leftrightarrow (x - 1)^3\sqrt{2x - 1} \ge (x - 1)^3\sqrt{x^2 - 2x} + (x^2 - 4x + 1)\sqrt{x^2 - 2x}$$
$$\Leftrightarrow (x^2 - 4x + 1)\left(\sqrt{x^2 - 2x} + \frac{(x - 1)^3}{\sqrt{2x - 1} + \sqrt{x^2 - 2x}}\right) \le 0 \Leftrightarrow x^2 - 4x + 1 \le 0 \Leftrightarrow 2 \le x \le 2 + \sqrt{3}.$$

## Bài tập tự luyện

Giải các bất phương trình sau:
1. $(x - 3)(\sqrt{2x - 1} + \sqrt{x})^2 \ge (x - 1)^2$.
2. $\sqrt{x + \dfrac{3}{x}} + \sqrt{2 - x + \dfrac{3}{2 - x}} \le 4$.
3. $\dfrac{x^2 + x - 2\sqrt[3]{2x + 3}}{\sqrt[3]{2x + 3} - 3} = \sqrt{x + 2}$.
4. $3\sqrt{2x + 5} + 2\sqrt{x + 2} \ge x^3 - 8x^2 + 25x - 13$.
5. $(2x + 4)\sqrt{5 - x^2} + (x - 1)\sqrt{5 + x^2} \le 7x + 5$.
6. $(x^2 - x - 6)\sqrt{x - 1} + (x - 2)\sqrt{x + 1} \ge 3x^2 - 9x + 2$.
