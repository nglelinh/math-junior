---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Bài toán 37 & Bài toán 39"
slug: "12-nhieu-cach-giai-cho-mot-bai-toan-37"
section: "Nhiều cách giải cho một bài toán"
author: "Bùi Trung Hiếu – Lê Mai – Trần Thanh Hưng"
issue: 516
month: 6
year: 2020
magazine_pages: "44–45"
lang: vi
permalink: /thtt/516/12-nhieu-cach-giai-cho-mot-bai-toan-37/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/516/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

**BÀI TOÁN 37.** *Giải phương trình sau:*

$$\sqrt{x^2 + x + 1} + \sqrt{x^2 - x + 1} = 2 \quad (1).$$

*Lời giải.* Do $\begin{cases} x^2 + x + 1 > 0 \\ x^2 - x + 1 > 0 \end{cases}, \; \forall x \in \mathbb{R}$ nên tập xác định của phương trình là $\mathbb{R}$.

**Cách 1.** Bình phương hai vế của (1) ta được:

$$2(x^2 + 1) + 2\sqrt{(x^2 + x + 1)(x^2 - x + 1)} = 4$$
$$\Leftrightarrow (x^2 + 1) + \sqrt{[(x^2 + 1) + x][(x^2 + 1) - x]} = 2$$
$$\Leftrightarrow (x^2 + 1) + \sqrt{x^4 + x^2 + 1} = 2.$$

Ta có: $\begin{cases} x^2 + 1 \ge 1; \; \forall x \in \mathbb{R} \\ x^4 + x^2 + 1 \ge 1; \; \forall x \in \mathbb{R} \end{cases}$ nên $(x^2 + 1) + \sqrt{x^4 + x^2 + 1} \ge 2$. Dấu "$=$" xảy ra khi và chỉ khi $x = 0$. Vậy PT đã cho có nghiệm duy nhất là $x = 0$.

**Cách 2.** Sử dụng hằng đẳng thức: $a^2 + b^2 = (a - b)^2 + 2ab; \; \forall a, b \in \mathbb{R}$ với $a = \sqrt[4]{x^2 + x + 1}; \; b = \sqrt[4]{x^2 - x + 1}$ ta có:

$$\text{VT}(1) = \left(\sqrt[4]{x^2 + x + 1} - \sqrt[4]{x^2 - x + 1}\right)^2 + 2\sqrt[4]{x^4 + x^2 + 1} \ge 2.$$

Dấu "$=$" xảy ra $\Leftrightarrow \begin{cases} \left(\sqrt[4]{x^2 + x + 1} - \sqrt[4]{x^2 - x + 1}\right)^2 = 0 \\ \sqrt[4]{x^4 + x^2 + 1} = 1 \end{cases} \Leftrightarrow \begin{cases} \sqrt[4]{x^2 + x + 1} = \sqrt[4]{x^2 - x + 1} \\ x^4 + x^2 + 1 = 1 \end{cases} \Leftrightarrow x = 0$.

Vậy PT đã cho có nghiệm duy nhất là $x = 0$.

**Cách 3.** Ta có

$$\sqrt{(x^2 + x + 1)(x^2 - x + 1)} = \sqrt{[(x^2 + 1) + x][(x^2 + 1) - x]} = \sqrt{x^4 + x^2 + 1} \ge 1.$$

Từ đó suy ra: $\sqrt{x^2 - x + 1} \ge \dfrac{1}{\sqrt{x^2 + x + 1}}$.

Do đó: $\text{VT}(1) \ge \sqrt{x^2 + x + 1} + \dfrac{1}{\sqrt{x^2 + x + 1}} \overset{\text{BĐT Cauchy}}{\ge} 2$.

Dấu "$=$" xảy ra khi và chỉ khi

$$\begin{cases} \sqrt{x^2 + x + 1} = \dfrac{1}{\sqrt{x^2 + x + 1}} \\ \sqrt{x^2 - x + 1} = \dfrac{1}{\sqrt{x^2 + x + 1}} \end{cases} \Leftrightarrow x = 0.$$

Vậy PT đã cho có nghiệm duy nhất là $x = 0$.

**Cách 4.** Áp dụng BĐT Cauchy cho hai số không âm ta có:

$$\sqrt{x^2 + x + 1} + \sqrt{x^2 - x + 1} \ge 2\sqrt{\sqrt{(x^2 + x + 1)(x^2 - x + 1)}}$$
$$\ge 2\sqrt[4]{[(x^2 + 1) + x][(x^2 + 1) - x]} = 2\sqrt[4]{x^4 + x^2 + 1} \ge 2.$$

Dấu "$=$" xảy ra khi và chỉ khi

$$\begin{cases} \sqrt{x^2 + x + 1} = \sqrt{x^2 - x + 1} \\ \sqrt[4]{x^4 + x^2 + 1} = 1 \end{cases} \Leftrightarrow x = 0.$$

Vậy PT đã cho có nghiệm duy nhất là $x = 0$.

**Cách 5.** Đặt $f(x) = \sqrt{x^2 + x + 1} + \sqrt{x^2 - x + 1}$, ta thấy $f(-x) = f(x) \Rightarrow f(x)$ là hàm số chẵn trên $\mathbb{R}$.

Ta xét hàm số $f(x) = \sqrt{x^2 + x + 1} + \sqrt{x^2 - x + 1}; \; \forall x \in [0; +\infty)$ có:

$$f'(x) = \frac{2x + 1}{2\sqrt{x^2 + x + 1}} + \frac{2x - 1}{2\sqrt{x^2 - x + 1}} \ge 0; \; \forall x \in [0; +\infty).$$

Ta có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/516/figures/fig-12-c5-bbt.svg' | relative_url }}" alt="Bảng biến thiên Cách 5">
</figure>

Dựa vào bảng biến thiên ta thấy $f(x) \ge 2; \; \forall x \in [0; +\infty); \; f(x) = 2 \Leftrightarrow x = 0$.

Vậy PT đã cho có nghiệm duy nhất là $x = 0$.

**Cách 6.** Ta có: $\sqrt{x^2 + x + 1} + \sqrt{x^2 - x + 1} = \sqrt{\left(x + \dfrac{1}{2}\right)^2 + \dfrac{3}{4}} + \sqrt{\left(x - \dfrac{1}{2}\right)^2 + \dfrac{3}{4}}$.

PT (1) có thể viết lại thành:

$$\sqrt{\left(x + \frac{1}{2}\right)^2 + \left(\frac{\sqrt{3}}{2}\right)^2} + \sqrt{\left(x - \frac{1}{2}\right)^2 + \left(-\frac{\sqrt{3}}{2}\right)^2} = 2 \quad (2).$$

Trong hệ trục tọa độ Descartes vuông góc $Oxy$ ta chọn các điểm $A\left(\dfrac{1}{2}; \dfrac{\sqrt{3}}{2}\right); \; B\left(-\dfrac{1}{2}; -\dfrac{\sqrt{3}}{2}\right); \; M(x; 0)$.

Khi đó: $AM = \sqrt{\left(x - \dfrac{1}{2}\right)^2 + \dfrac{3}{4}}$; $BM = \sqrt{\left(x + \dfrac{1}{2}\right)^2 + \dfrac{3}{4}}$; $AB = 2$.

Do đó, PT (2) là $AM + BM = AB \Rightarrow A; B; M$ là ba điểm thẳng hàng. Dễ thấy PT đường thẳng $AB$ có dạng $\sqrt{3}x - y = 0$. Do $A; B; M$ thẳng hàng nên ta có $x = 0$. Vậy PT có nghiệm duy nhất $x = 0$.

**Cách 7.** Trong mặt phẳng tọa độ $Oxy$, chọn hai vectơ: $\vec{u} = \left(-x + \dfrac{1}{2}; \dfrac{\sqrt{3}}{2}\right)$; $\vec{v} = \left(x + \dfrac{1}{2}; \dfrac{\sqrt{3}}{2}\right)$.

Ta có: $|\vec{u}| = \sqrt{\left(x - \dfrac{1}{2}\right)^2 + \dfrac{3}{4}}$; $|\vec{v}| = \sqrt{\left(x + \dfrac{1}{2}\right)^2 + \dfrac{3}{4}}$; $|\vec{u} + \vec{v}| = 2$. Khi đó PT (2) có thể viết thành:

$$|\vec{u}| + |\vec{v}| = |\vec{u} + \vec{v}| \quad (3).$$

Mặt khác (3) xảy ra khi và chỉ khi $\begin{cases} \vec{u} = k\vec{v} \\ k \ge 0 \end{cases}$

$$\Leftrightarrow \begin{cases} -x + \dfrac{1}{2} = k\left(x + \dfrac{1}{2}\right) \\ \dfrac{\sqrt{3}}{2} = k\dfrac{\sqrt{3}}{2} \\ k \ge 0 \end{cases} \Leftrightarrow \begin{cases} k = 1 \\ x = 0 \end{cases}.$$

Vậy PT có nghiệm duy nhất $x = 0$.

**Cách 8.** Đặt $f(x) = \sqrt{x^2 + x + 1} + \sqrt{x^2 - x + 1}$ ta thấy $f(-x) = f(x) \Rightarrow f(x)$ là hàm số chẵn trên $\mathbb{R}$.

Ta xét hàm số $f(x) = \sqrt{x^2 + x + 1} + \sqrt{x^2 - x + 1}; \; \forall x \in [0; +\infty)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/516/figures/fig-12-c8.svg' | relative_url }}" alt="Hình vẽ Cách 8">
</figure>

Trên tia $Ox$ lấy điểm $A$, trên tia đối của tia $Ox$ lấy điểm $B$ sao cho $OA = OB = 1$. Trên tia $Ot$ tạo với tia $Ox$ một góc bằng $60^\circ$ ta lấy điểm $M$ và đặt $OM = x$. Áp dụng định lý hàm số côsin trong $\triangle OAM$ và $\triangle OBM$ ta có: $MA^2 = x^2 + x + 1; \; MB^2 = x^2 - x + 1$.

Do đó, PT (1) là $AM + BM = AB$. Điều này chỉ xảy ra khi $M \equiv O$, tức là $x = 0$.

Vậy PT có nghiệm duy nhất $x = 0$.

*BÙI TRUNG HIẾU (GV THPT Trần Hưng Đạo, Tứ Kỳ, Hải Dương)*

*Nhận xét.* Ngoài 8 cách giải của bạn *Bùi Trung Hiếu*, Tòa soạn xin hoan nghênh các bạn sau cũng đóng góp nhiều cách giải cho bài toán này: **Hà Nội:** *Lê Ngọc Tùng*, 9A, THCS Nguyễn Trực, Thanh Oai, *Trần Quốc Hội*, GV THCS Tự Lập, Mê Linh; **Nghệ An:** *Trần Ngọc Cường*, GV THPT Mường Quạ, Con Cuông; **Gia Lai:** *Cao Hải Vân*, GV THPT Nguyễn Chí Thanh, Pleiku;

*LÊ MAI (Hà Nội)*

---

## MỜI GIẢI BÀI TOÁN 39

*Mời các bạn gửi lời giải **BÀI TOÁN 39** dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 31.7.2020.*

**BÀI TOÁN 39.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Gọi $D$ là điểm chính giữa cung $\wideparen{BC}$ không chứa $A$. Vẽ đường tròn tâm $O'$ qua $A, D$. Đường tròn này cắt $AB$ tại $E$ ($E$ khác $A, B$), cắt $AC$ tại $G$ ($G$ khác $A, C$). Gọi trung điểm của $BC, EG$ theo thứ tự là $H, K$. Chứng minh rằng $KH$ vuông góc với $AD$.*

*TRẦN THANH HƯNG (GV THCS Võ Trứ, Tuy An, Phú Yên)*
