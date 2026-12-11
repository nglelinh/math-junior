---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Giải bài toán 94 & Đề bài toán 96"
slug: "11-nhieu-cach-giai-cho-mot-bai-toan-94"
section: "Nhiều cách giải cho một bài toán"
author: "Trần Minh Vũ, Hoàng Chi & Nguyễn Văn Bản"
issue: 574
month: 4
year: 2025
magazine_pages: "44–45"
lang: vi
permalink: /thtt/574/11-nhieu-cach-giai-cho-mot-bai-toan-94/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

### BÀI TOÁN 94
*Giải phương trình sau trên tập số thực:*
$$(1 - x)\sqrt{1 + x} + (1 + x)\sqrt{1 - x} = 2\sqrt{1 + x^2}.$$

**Lời giải.**

**Cách 1.** ĐK: $-1 \le x \le 1$. Phương trình được viết lại dưới dạng:
$$(\sqrt{1 + x} - 1) + (\sqrt{1 - x} - 1) + x(\sqrt{1 - x} - \sqrt{1 + x}) = 2(\sqrt{1 + x^2} - 1).$$
Bằng cách nhân lượng liên hợp ta được:
$$\left(\frac{x}{\sqrt{1 + x} + 1}\right) + \left(\frac{-x}{\sqrt{1 - x} + 1}\right) + x\left(\frac{-2x}{\sqrt{1 - x} + \sqrt{1 + x}}\right) = 2\left(\frac{x^2}{\sqrt{1 + x^2} + 1}\right)$$
$$\Leftrightarrow x\left(\frac{1}{\sqrt{1 + x} + 1} - \frac{1}{\sqrt{1 - x} + 1}\right) - \frac{2x^2}{\sqrt{1 - x} + \sqrt{1 + x}} = \frac{2x^2}{\sqrt{1 + x^2} + 1}$$
$$\Leftrightarrow x\left(\frac{-2x}{(\sqrt{1 + x} + 1)(\sqrt{1 - x} + 1)(\sqrt{1 - x} + \sqrt{1 + x})}\right) - \frac{2x^2}{\sqrt{1 - x} + \sqrt{1 + x}} - \frac{2x^2}{\sqrt{1 + x^2} + 1} = 0$$
$$\Leftrightarrow -2x^2\left(\frac{1}{(\sqrt{1 + x} + 1)(\sqrt{1 - x} + 1)(\sqrt{1 - x} + \sqrt{1 + x})} + \frac{1}{\sqrt{1 - x} + \sqrt{1 + x}} + \frac{1}{\sqrt{1 + x^2} + 1}\right) = 0.$$
Tới đây ta thấy rằng phương trình chỉ có nghiệm $x = 0$ thỏa mãn điều kiện.

**Cách 2.** ĐK: $-1 \le x \le 1$. Khi đó, vì hai vế của phương trình là các số không âm nên bình phương hai vế ta được phương trình tương đương:
$$(1 - x)^2(1 + x) + 2(1 - x^2)\sqrt{1 - x^2} + (1 + x)^2(1 - x) = 4(1 + x^2)$$
$$\Leftrightarrow 2(1 - x^2) + 2(1 - x^2)\sqrt{1 - x^2} = 4(1 + x^2) \Leftrightarrow (1 - x^2)\sqrt{1 - x^2} = 1 + 3x^2.$$
Đến đây vì hai vế đều không âm, ta tiếp tục bình phương và được phương trình tương đương:
$$(1 - x^2)^3 = (1 + 3x^2)^2 \Leftrightarrow 1 - 3x^2 + 3x^4 - x^6 = 1 + 6x^2 + 9x^4$$
$$\Leftrightarrow x^6 + 6x^4 + 9x^2 = 0 \Leftrightarrow x^2(x^4 + 6x^2 + 9) = 0.$$
Tới đây, vì $x^4 + 6x^2 + 9 \ge 9$ nên phương trình đã cho chỉ có nghiệm $x = 0$ thỏa mãn ĐK.

**Cách 3.** ĐK: $-1 \le x \le 1$. Đặt $a = \sqrt{1 - x}; b = \sqrt{1 + x}, a, b \ge 0$ thì phương trình đã cho trở thành:
$$a^2b + ab^2 = 2\sqrt{2 - a^2b^2} \quad \text{với } 0 \le ab \le \sqrt{2} \quad (*).$$
Mặt khác ta có: $a^2 + b^2 = 1 - x + 1 + x = 2$ nên ta có hệ phương trình:
$$\begin{cases} a^2 + b^2 = 2 & (1) \\ a^2b + ab^2 = 2\sqrt{2 - a^2b^2} & (2) \end{cases}.$$
Với ĐK $(*)$ ta có:
$$\begin{aligned}
(2) &\Leftrightarrow a^4b^2 + a^2b^4 + 2a^3b^3 = 8 - 4a^2b^2 \\
&\Leftrightarrow a^2b^2(a^2 + b^2) + 2a^3b^3 + 4a^2b^2 = 8 \\
&\Leftrightarrow 2a^2b^2 + 2a^3b^3 + 4a^2b^2 = 8 \quad (\text{do } (1)) \\
&\Leftrightarrow a^3b^3 + 3a^2b^2 - 4 = 0 \Leftrightarrow (ab - 1)(ab + 2)^2 = 0 \Leftrightarrow ab = 1 \quad (\text{do } (*)).
\end{aligned}$$
Với $ab = 1$, ta có: $\sqrt{1 - x}\cdot\sqrt{1 + x} = 1 \Leftrightarrow \sqrt{1 - x^2} = 1 \Leftrightarrow 1 - x^2 = 1 \Leftrightarrow x = 0$.
Vậy phương trình đã cho chỉ có nghiệm $x = 0$ thỏa mãn ĐK.

**Cách 4.** ĐK: $-1 \le x \le 1$, bình phương hai vế ta được:
$$(1 - x^2)(2 + 2\sqrt{1 - x^2}) = 4(1 + x^2) \Leftrightarrow (1 - x^2)(1 + \sqrt{1 - x^2}) = 2(1 + x^2).$$
Đặt $t = \sqrt{1 - x^2} \ge 0 \Rightarrow t^2 = 1 - x^2 \Leftrightarrow x^2 = 1 - t^2$.
Ta được phương trình:
$$t^2(1 + t) = 2(1 + 1 - t^2) \Leftrightarrow t^3 + 3t^2 - 4 = 0 \Leftrightarrow (t - 1)(t + 2)^2 = 0.$$
Đến đây, ta được $t = 1 \Rightarrow x = 0$. Vậy phương trình đã cho chỉ có nghiệm $x = 0$ thỏa mãn ĐK.

**Cách 5.** ĐK: $-1 \le x \le 1$. Phương trình được viết lại: $\sqrt{1 - x^2}(\sqrt{1 + x} + \sqrt{1 - x}) = 2\sqrt{1 + x^2}$.
Hai vế đều không âm, bình phương hai vế ta được phương trình tương đương:
$$(1 - x^2)(2 + 2\sqrt{1 - x^2}) = 4(1 + x^2) \Leftrightarrow (1 - x^2)(1 + \sqrt{1 - x^2}) = 2(1 + x^2).$$
Với điều kiện đã cho, đặt $x = \cos t, t \in [0; \pi]$, ta được phương trình:
$$\sin^2 t(1 + \sin t) = 2\left[1 + (1 - \sin^2 t)\right] \Leftrightarrow \sin^3 t + 3\sin^2 t - 4 = 0 \Leftrightarrow \left[\begin{aligned} &\sin t = 1 \\ &\sin t = -2 \text{ (loại)} \end{aligned}\right..$$
Với $\sin t = 1 \Rightarrow x = \cos t = 0$, thử lại $x = 0$ là nghiệm của phương trình đã cho.

**Cách 6.** ĐK: $-1 \le x \le 1$, phương trình được viết lại:
$$\sqrt{1 - x^2}(\sqrt{1 + x} + \sqrt{1 - x}) = 2\sqrt{1 + x^2}.$$
Áp dụng bất đẳng thức Bunyakovsky, ta có:
$$\sqrt{1 + x} + \sqrt{1 - x} \le \sqrt{(1^2 + 1^2)\left((\sqrt{1 + x})^2 + (\sqrt{1 - x})^2\right)} = 2$$
và $\sqrt{1 - x^2} \le \sqrt{1 + x^2}$.
Do đó: $\sqrt{1 - x^2}(\sqrt{1 + x} + \sqrt{1 - x}) \le 2\sqrt{1 + x^2}$.
Dấu bằng xảy ra khi và chỉ khi $x = 0$. Thử lại $x = 0$ là nghiệm của phương trình đã cho.

*Trần Minh Vũ (GV THPT chuyên Gia Lai)*

*Nhận xét.* Kỳ này có 4 bạn học sinh đến từ Tiền Giang, Sóc Trăng và TP. Hồ Chí Minh đóng góp các cách giải tương tự Cách 3 và Cách 6 ở trên. *(Hoàng Chi — Hà Nội)*

---

### BÀI TOÁN 96 (Đề ra kỳ này)
*Mời các bạn gửi lời giải BÀI TOÁN 96 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 30/5/2025.*

**BÀI TOÁN 96.** *Cho tam giác đều $ABC$ cạnh $a$. $P$ là một điểm nằm trong tam giác. Biết rằng $PA = 1; PB = \sqrt{3}; PC = 2$, tìm $a$?*

*Nguyễn Văn Bản (GV THCS Thanh Yên, Điện Biên)*
