---
layout: thtt_article
title: "Tổng quát hóa một bất đẳng thức và những ứng dụng"
slug: "02-tong-quat-hoa-mot-bat-dang-thuc-va-nhung-ung-dung"
section: "Dành cho Trung học cơ sở"
author: "Vũ Đức Sơn (SV ĐHKHTN–ĐHQG Hà Nội)"
issue: 277
month: "07"
year: 2000
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/277/02-tong-quat-hoa-mot-bat-dang-thuc-va-nhung-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/277/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Sau mỗi lần chứng minh xong các bất đẳng thức (BĐT), các bạn có hay tổng quát hóa các BĐT vừa chứng minh được không? Việc này nếu được sẽ không chỉ làm đẹp và phong phú thêm các BĐT mà đôi khi còn đem lại những ứng dụng không nhỏ. Ví dụ cụ thể dưới đây sẽ minh họa điều đó.

Chúng ta hãy bắt đầu với một BĐT quen thuộc:

$$\frac{a^2 + b^2}{2} \ge \left(\frac{a + b}{2}\right)^2 \qquad (1) \quad \forall a, b \in \mathbb{R}$$

Đẳng thức xảy ra khi và chỉ khi $a = b$.

BĐT (1) có thể tổng quát hóa như sau:

$$\frac{a^{2k} + b^{2k}}{2} \ge \left(\frac{a + b}{2}\right)^{2k} \qquad (2) \quad \forall a, b \in \mathbb{R},\; k \in \mathbb{N}^*$$

Đẳng thức xảy ra $\Leftrightarrow a = b$.

Bạn đọc tự chứng minh (2) bằng quy nạp theo $k$.

Với số mũ lẻ thì có xảy ra BĐT tương tự không? Ta sẽ chứng minh:

$$\frac{a^3 + b^3}{2} \ge \left(\frac{a + b}{2}\right)^3 \qquad (3) \quad \text{với } a + b \ge 0$$

Ta có:

$$\begin{aligned}
\frac{a^3 + b^3}{2} - \left(\frac{a + b}{2}\right)^3
&= \left(\frac{a + b}{2}\right)\left[a^2 - ab + b^2 - \frac{(a + b)^2}{4}\right] \\
&= \frac{3}{8}(a + b)(a - b)^2 \ge 0 \quad (\text{do } a + b \ge 0).
\end{aligned}$$

Đẳng thức xảy ra $\Leftrightarrow a^2 = b^2$.

BĐT (3) có sự tổng quát:

$$\frac{a^{2k+1} + b^{2k+1}}{2} \ge \left(\frac{a + b}{2}\right)^{2k+1} \qquad (4)$$

với $a + b \ge 0,\; k \in \mathbb{N}^*$.

Đẳng thức xảy ra $\Leftrightarrow a^2 = b^2$. Thật vậy, không mất tổng quát, giả sử $a \ge b$.

Áp dụng BĐT (2) và do $a + b \ge 0$ ta có:

$$\left(\frac{a + b}{2}\right)^{2k+1} = \left(\frac{a + b}{2}\right)\left(\frac{a + b}{2}\right)^{2k} \le \frac{a + b}{2} \cdot \frac{a^{2k} + b^{2k}}{2} \qquad (5)$$

Xét hiệu:

$$\begin{aligned}
2(a^{2k+1} + b^{2k+1}) - (a + b)(a^{2k} + b^{2k})
&= a^{2k+1} + b^{2k+1} - ab^{2k} - a^{2k}b \\
&= (a - b)(a^{2k} - b^{2k}) \ge 0
\end{aligned}$$

(do $a \ge b$ và $a \ge -b \Rightarrow a^2 \ge b^2 \Rightarrow a^{2k} \ge b^{2k}$)

$$\Rightarrow (a + b)(a^{2k} + b^{2k}) \le 2(a^{2k+1} + b^{2k+1}) \qquad (6).$$

Từ (5) và (6) ta sẽ có (4). Đẳng thức xảy ra $\Leftrightarrow a^2 = b^2$.

Lưu ý thêm rằng nếu $a + b \le 0$ thì:

$$\frac{a^{2k+1} + b^{2k+1}}{2} \le \left(\frac{a + b}{2}\right)^{2k+1} \qquad (7),\; k \in \mathbb{N}^*$$

BĐT (7) là dạng khác của BĐT (4) vì nếu ta đặt $a = -u, b = -v$ thì $u + v \ge 0$ và (7) trở thành BĐT dạng (4).

Bây giờ, phối hợp các BĐT (2) và (4) ta được BĐT:

$$\frac{a^n + b^n}{2} \ge \left(\frac{a + b}{2}\right)^n \qquad (8) \quad \text{với } a + b \ge 0,\; n \in \mathbb{N}^*$$

Đẳng thức xảy ra $\Leftrightarrow \begin{cases} a = b & \text{nếu } n \text{ chẵn} \\ a^2 = b^2 & \text{nếu } n \text{ lẻ} \\ a, b \text{ bất kì} & \text{nếu } n = 1 \end{cases}$

Các BĐT (2), (4) và (8) có nhiều ứng dụng, đặc biệt trong việc giải phương trình và chứng minh các BĐT. Sau đây là các ví dụ:

**Ví dụ 1.** *Giải phương trình:*

$$(x + 1)^6 + (x + \sqrt{5})^6 = 18 - 8\sqrt{5}$$

*Giải.* Áp dụng BĐT (2) ta có:

$$\frac{(x + 1)^6 + (x + \sqrt{5})^6}{2} = \frac{(-x - 1)^6 + (x + \sqrt{5})^6}{2} \ge \left(\frac{\sqrt{5} - 1}{2}\right)^6 = 9 - 4\sqrt{5}$$

$$\Rightarrow (x + 1)^6 + (x + \sqrt{5})^6 \ge 18 - 8\sqrt{5}.$$

Đẳng thức xảy ra $\Leftrightarrow -x - 1 = x + \sqrt{5} \Leftrightarrow x = -(1 + \sqrt{5})/2$.

Vậy, phương trình có nghiệm duy nhất $x = -(1 + \sqrt{5})/2$.

**Ví dụ 2.** *Tìm tất cả các cặp số thực $(x, y)$ thỏa mãn:*

$$\sqrt[19]{x^2 + y^2 - x} + \sqrt[19]{y^2 - x^2 + x} = 2\sqrt[19]{y^2}$$

*Giải:* Đặt $a = \sqrt[19]{x^2 + y^2 - x}$, $b = \sqrt[19]{y^2 - x^2 + x}$ thì $a + b = 2\sqrt[19]{y^2} \ge 0$.

Áp dụng BĐT (4), ta được:

$$y^2 = \left(\frac{a + b}{2}\right)^{19} \le \frac{a^{19} + b^{19}}{2} = y^2$$

$\Rightarrow$ Phương trình đã cho tương đương với $(x^2 + y^2 - x)^2 = (y^2 - x^2 + x)^2$, từ đó giải ra ta được các cặp $(x, y)$ cần tìm:

$$\begin{cases} x \text{ tùy ý} \\ y = 0 \end{cases} \quad ; \quad \begin{cases} x = 0 \text{ hoặc } x = 1 \\ y \text{ tùy ý} \end{cases}$$

**Ví dụ 3.** *Cho các số dương $a, b, c$ và số nguyên $k \ge 1$. Chứng minh rằng:*

$$\left(\frac{a}{b + c}\right)^k + \left(\frac{b}{c + a}\right)^k + \left(\frac{c}{a + b}\right)^k \ge \frac{3}{2^k} \qquad (*)$$

*Giải.* Nhân vế trái của $(*)$ với $2^k$ rồi áp dụng BĐT (8) ta có:

$$\left(\frac{2}{b + c}\right)^k \cdot a^k + \left(\frac{2}{c + a}\right)^k \cdot b^k + \left(\frac{2}{a + b}\right)^k \cdot c^k \ge \frac{2a^k}{b^k + c^k} + \frac{2b^k}{c^k + a^k} + \frac{2c^k}{a^k + b^k}.$$

Thành thử, để chứng minh bất đẳng thức đã cho, ta chỉ cần chứng minh:

$$\frac{x}{y + z} + \frac{y}{z + x} + \frac{z}{x + y} \ge \frac{3}{2} \quad \text{với } x = a^k,\; y = b^k,\; z = c^k.$$

Đây là BĐT quen thuộc. Việc chứng minh xin dành cho bạn đọc!

**Ví dụ 4.** *Cho số nguyên lẻ $k > 1$ và $x, y, z, t$ là các số thực thỏa mãn:*

$$\begin{cases} x \ge z,\; y \ge t \\ \sqrt[k]{x} + \sqrt[k]{y} = \sqrt[k]{z} + \sqrt[k]{t} + \sqrt[k]{2^{k-1}} \end{cases}$$

*Chứng minh rằng:* $\sqrt[k]{x - z} + \sqrt[k]{y - t} \ge 1$.

*Giải.* Áp dụng BĐT (4), ta được:

$$\left(\frac{\sqrt[k]{x} - \sqrt[k]{z}}{2}\right)^k = \left(\frac{\sqrt[k]{x} + \sqrt[k]{-z}}{2}\right)^k \le \frac{x - z}{2} \quad (\text{do } k \text{ lẻ và } x \ge z)$$

$$\Rightarrow \sqrt[k]{x - z} \ge \frac{\sqrt[k]{2}}{2}(\sqrt[k]{x} - \sqrt[k]{z}) \quad (\text{đẳng thức xảy ra } \Leftrightarrow x^2 = z^2)$$

Tương tự: $\sqrt[k]{y - t} \ge \frac{\sqrt[k]{2}}{2}(\sqrt[k]{y} - \sqrt[k]{t})$ (đẳng thức xảy ra $\Leftrightarrow y^2 = t^2$).

Từ đó suy ra:

$$\sqrt[k]{x - z} + \sqrt[k]{y - t} \ge \frac{\sqrt[k]{2}}{2}\left(\sqrt[k]{x} + \sqrt[k]{y} - \sqrt[k]{z} - \sqrt[k]{t}\right) = \frac{\sqrt[k]{2}}{2} \cdot \sqrt[k]{2^{k-1}} = 1 \Rightarrow \text{đpcm.}$$

(Bạn đọc tự xét các trường hợp xảy ra dấu đẳng thức).

**Ví dụ 5.** *Cho các số dương $a, b, c$. Chứng minh rằng:*

$$(a + b - c)^n + (b + c - a)^n + (c + a - b)^n \ge a^n + b^n + c^n \qquad \forall n \in \mathbb{N}^*$$

*Giải.* Với $n = 1$, BĐT trở nên tầm thường. Xét $n \ge 2$:

Đặt $b + c - a = x$, $c + a - b = y$, $a + b - c = z$ thì $x + y = 2c \ge 0$, $y + z = 2a \ge 0$, $z + x = 2b \ge 0$, và BĐT phải chứng minh trở thành:

$$x^n + y^n + z^n \ge \left(\frac{x + y}{2}\right)^n + \left(\frac{y + z}{2}\right)^n + \left(\frac{z + x}{2}\right)^n \qquad \forall n \in \mathbb{N}^*$$

Việc chứng minh BĐT này không khó khăn gì nếu ta áp dụng BĐT (8).

## Bài tập áp dụng

**Bài 1.** Giải các phương trình:
a) $x^{100} + (x + 6)^{100} = 2 \cdot 3^{100}$.
b) $\sqrt[17]{x^3 + 3x - 3} + \sqrt[17]{5 - 3x - x^3} = 2$.

**Bài 2.** Chứng minh rằng:
$$x^{2k} + (x + 1)^{2k} + (x + 3)^{2k} + (x + 4)^{2k} \ge 2 + 2^{2k+1}$$
với $x \in \mathbb{R}$ và $k \in \mathbb{N}^*$. Đẳng thức xảy ra khi nào?

**Bài 3.** Cho số nguyên lẻ $k > 1$ và các số thực $x_1, x_2, \dots, x_n$ thỏa mãn:
$$2^{k-1} \le x_n \le x_{n-1} \le \dots \le x_1 \le 2^{2k-1}$$
Chứng minh rằng:
$$\sqrt[k]{2^{2k-1} - x_1} + \sqrt[k]{x_1 - x_2} + \dots + \sqrt[k]{x_{n-1} - x_n} + \sqrt[k]{x_n - 2^{k-1}} \ge 1.$$
