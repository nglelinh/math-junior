---
layout: thtt_article
title: "Giải bài kỳ trước (Số 540)"
slug: "07-giai-bai-ky-truoc-540"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 544
month: 10
year: 2022
magazine_pages: "21–29"
pages: "21–29"
lang: vi
permalink: /thtt/544/07-giai-bai-ky-truoc-540/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/540 (Lớp 6)
*Chứng minh rằng*
$$1 + \frac{1}{\sqrt{2} } + \frac{1}{\sqrt{3} } + \ldots + \frac{1}{\sqrt{2022} } > 2(\sqrt{2023} - 1).$$

*Lời giải.* Chú ý: Với số nguyên dương $n$ tùy ý thì có $\dfrac{1}{\sqrt{n} } > 2(\sqrt{n+1} - \sqrt{n})$.

Thực vậy, từ
$$2\sqrt{n}(\sqrt{n+1} - \sqrt{n}) = (\sqrt{n} + \sqrt{n})(\sqrt{n+1} - \sqrt{n}) < (\sqrt{n+1} + \sqrt{n})(\sqrt{n+1} - \sqrt{n}) = n + 1 - n = 1$$
dẫn đến $2\sqrt{n}(\sqrt{n+1} - \sqrt{n}) < 1$, suy ra kết quả.

Sử dụng Chú ý trên, cho $n$ lấy các giá trị từ $1$ đến $2022$ ta được:
$$\begin{aligned}
\frac{1}{\sqrt{1} } + \frac{1}{\sqrt{2} } + \frac{1}{\sqrt{3} } + \ldots + \frac{1}{\sqrt{2022} } &> 2(\sqrt{2} - \sqrt{1}) + 2(\sqrt{3} - \sqrt{2}) + 2(\sqrt{4} - \sqrt{3}) + \ldots \\
&\quad + 2(\sqrt{2022} - \sqrt{2021}) + 2(\sqrt{2023} - \sqrt{2022}) = 2(\sqrt{2023} - 1).
\end{aligned}$$

*Nhận xét.* Nhiều bạn gửi lời giải đúng (tiêu biểu: Lê Tuấn Hiệp – Hưng Yên; Nguyễn Tất Hân – Nghệ An; Nguyễn Chánh Thiện – TP. Hồ Chí Minh). — *Nguyễn Việt Hải*

---

### Bài T2/540 (Lớp 7)
*Cho*
$$A = 1 + \frac{1}{2}(1 + 2) + \frac{1}{3^2}(1 + 2 + 3)^2 + \ldots + \frac{1}{n^{n-1} }(1 + 2 + \ldots + n)^{n-1} + \ldots + \frac{1}{2021^{2020} }(1 + 2 + \ldots + 2021)^{2020}.$$
*Hãy so sánh $A$ với $\left(2^{2020}\right)^{20}$.*

*Lời giải.* Mỗi số hạng của $A$ đều có dạng $\dfrac{1}{n^{n-1} }(1 + 2 + \ldots + n)^{n-1}$ ($n \in \mathbb{N}^*$). Ta có:
$$\frac{1}{n^{n-1} }(1 + 2 + \ldots + n)^{n-1} = \frac{1}{n^{n-1} }\left(\frac{n(n+1)}{2}\right)^{n-1} = \left(\frac{n+1}{2}\right)^{n-1}.$$
Thay $n = 1, 2, \ldots, 2021$, ta có:
$$A = 1 + \frac{3}{2} + \left(\frac{4}{2}\right)^2 + \ldots + \left(\frac{2022}{2}\right)^{2020}.$$
Dựa vào nhận xét: *Với $a > b > 1$, $m, n$ là các số tự nhiên và $m > n$, thì $a^m > b^n$* $(*)$, ta có:
$$1 < \frac{3}{2} < \left(\frac{4}{2}\right)^2 < \ldots < \left(\frac{2022}{2}\right)^{2020}.$$
Biểu thức $A$ gồm $2021$ số hạng, trong đó có $2020$ số hạng đều nhỏ hơn số hạng $\left(\dfrac{2022}{2}\right)^{2020}$ nên:
$$A < 2021 \cdot \left(\frac{2022}{2}\right)^{2020} = 2021 \cdot 1011^{2020} < 1024^{2020} \cdot 1024^{2020} = 1024^{4040} = (2^{10})^{4040} = (2^{20})^{2020} = \left(2^{2020}\right)^{20}.$$
Vậy $A < \left(2^{2020}\right)^{20}$.

*Nhận xét.* Tuyên dương các bạn có lời giải chặt chẽ, ngắn gọn (Hà Nội, Nghệ An, Hà Tĩnh, TP. Hồ Chí Minh). — *Phạm Thị Bạch Ngọc*

---

### Bài T3/540
*Tính tổng*
$$S = \frac{a}{1 - a^2} + \frac{a^2}{1 - a^4} + \frac{a^4}{1 - a^8} + \ldots + \frac{a^{2^n} }{1 - a^{2^{n+1} } }$$
*với $a = \sqrt[2^n]{2},\ n = 2022$.*

*Lời giải.* Ta có:
$$\begin{aligned}
S &= \frac{a}{1 - a^2} + \frac{a^2}{1 - a^4} + \ldots + \frac{a^{2^n} }{1 - a^{2^{n+1} } } \\
&= \frac{1}{2}\left[\left(\frac{1}{1 - a} - \frac{1}{1 + a}\right) + \left(\frac{1}{1 - a^2} - \frac{1}{1 + a^2}\right) + \ldots + \left(\frac{1}{1 - a^{2^n} } - \frac{1}{1 + a^{2^n} }\right)\right] \\
&= \frac{1}{2}\left[\frac{1}{1 - a} + \left(-\frac{1}{1 + a} + \frac{1}{1 - a^2}\right) + \left(-\frac{1}{1 + a^2} + \frac{1}{1 - a^4}\right) + \ldots + \left(-\frac{1}{1 + a^{2^{n-1} } } + \frac{1}{1 - a^{2^n} }\right) - \frac{1}{1 + a^{2^n} }\right] \\
&= \frac{1}{2}\left[\frac{1}{1 - a} + \left(\frac{a}{1 - a^2} + \frac{a^2}{1 - a^4} + \ldots + \frac{a^{2^{n-1} } }{1 - a^{2^n} }\right) - \frac{1}{1 + a^{2^n} }\right] \\
&= \frac{1}{2}\left[\frac{1}{1 - a} + S - \frac{a^{2^n} }{1 - a^{2^{n+1} } } - \frac{1}{1 + a^{2^n} }\right].
\end{aligned}$$
Suy ra $S = \dfrac{1}{1 - a} - \dfrac{a^{2^n} }{1 - a^{2^{n+1} } } - \dfrac{1}{1 + a^{2^n} }$.

Thay $a = \sqrt[2^n]{2}$, ta có:
$$S = \frac{1}{1 - \sqrt[2^n]{2} } - \frac{2}{1 - 4} - \frac{1}{3} = \frac{1}{1 - \sqrt[2^n]{2} } + \frac{1}{3}.$$
Với $n = 2022$ ta có $S = \dfrac{1}{3} + \dfrac{1}{1 - \sqrt[2^{2022}]{2} }$.

*Nhận xét.* Nhiều bạn gửi đáp số đúng (Hà Tĩnh, TP. Hồ Chí Minh, Thanh Hóa, Phú Thọ). — *Vũ Đình Hòa*

---

### Bài T4/540
*Cho tam giác $ABC$ vuông tại $A$. Lấy điểm $D$ trên cạnh $BC$ thỏa mãn hệ thức*
$$\frac{2}{AD^2} = \frac{1}{DB^2} + \frac{1}{DC^2}.$$
*Chứng minh rằng $D$ là trung điểm cạnh $BC$ hoặc $D$ là chân đường phân giác góc $A$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/figures/fig-07-t4.svg' | relative_url }}" alt="Hình vẽ bài T4/540">
</figure>

*Lời giải.* Hạ $DE \perp AB$ và $DF \perp AC$ ($E \in AB,\ F \in AC$). Đặt $DE = x,\ DF = y$, ta có $AD^2 = x^2 + y^2$ $(1)$.

Hơn nữa, áp dụng hệ quả của định lí Thales ta có:
$$\frac{x}{b} = \frac{BD}{BC} \Rightarrow x = \frac{b \cdot BD}{a} \quad (2).$$
Tương tự, $y = \dfrac{c \cdot CD}{a}$ $(3)$.

Ta có $\dfrac{2}{AD^2} = \dfrac{1}{BD^2} + \dfrac{1}{CD^2}$ $(4)$. Thay $(1), (2), (3)$ vào $(4)$ và rút gọn ta được:
$$(BD^2 - CD^2)(b^2 \cdot BD^2 - c^2 \cdot CD^2) = 0.$$
- **TH1:** $BD^2 - CD^2 = 0 \Leftrightarrow BD = CD$, nên $D$ là trung điểm của $BC$.
- **TH2:** $b^2 \cdot BD^2 - c^2 \cdot CD^2 = 0 \Leftrightarrow \dfrac{BD}{CD} = \dfrac{c}{b} = \dfrac{AB}{AC}$. Do đó $D$ là chân đường phân giác đỉnh $A$.

Vậy $D$ là trung điểm của $BC$ hoặc là chân đường phân giác góc $A$.

*Nhận xét.* Nhiều bạn gửi lời giải tốt (Hà Tĩnh, Hà Nội). — *Nguyễn Thanh Hồng*

---

### Bài T5/540
*Tìm nghiệm nguyên của phương trình*
$$9x^2 - 6x - 3 + 32\sqrt{3x + 1} = 64.$$

*Lời giải.* Điều kiện: $x \ge -\dfrac{1}{3}$. Phương trình có thể viết thành:
$$(3x + 1)^2 - 4(3x + 1) + 32\sqrt{3x + 1} = 64.$$
Đặt $t = \sqrt{3x + 1} \ge 0$. Ta được:
$$t^4 - 4t^2 + 32t - 64 = 0 \Leftrightarrow (t - 2)(t^3 + 2t^2 + 32) = 0 \Leftrightarrow t = 2 \quad (\text{vì } t^3 + 2t^2 + 32 > 0,\ \forall t \ge 0).$$
Ta có $t = \sqrt{3x + 1} = 2 \Leftrightarrow 3x + 1 = 4 \Leftrightarrow x = 1$ là số nguyên thỏa mãn đầu bài. Vậy phương trình có nghiệm duy nhất $x = 1$.

*Nhận xét.* Một số bạn có cách giải khác:
1. Biến đổi phương trình thành $(3x + 1)^2 = (8 - 2\sqrt{3x + 1})^2 \Leftrightarrow 3x + 1 = 8 - 2\sqrt{3x + 1}$ hoặc $3x + 1 = -8 + 2\sqrt{3x + 1}$.
2. Biến đổi phương trình về dạng tích $3(x - 1)\left(3x + 1 + \dfrac{32}{\sqrt{3x + 1} + 2}\right) = 0 \Leftrightarrow x = 1$.

Nhiều bạn gửi lời giải tốt (Thanh Hóa, TP. Hồ Chí Minh, Hà Tĩnh, Vĩnh Phúc, Bình Định, Nghệ An, Hà Nội, Đà Nẵng, Phú Thọ). — *Nguyễn Anh Dũng*

---

### Bài T6/540
*Gọi $(x; y; z)$ là một hoán vị của ba số thực dương $a, b, c$. Chứng minh rằng*
$$\frac{x^2}{\sqrt{ab(a + 2c)(b + 2c)} } + \frac{y^2}{\sqrt{bc(b + 2a)(c + 2a)} } + \frac{z^2}{\sqrt{ca(c + 2b)(a + 2b)} } \ge 1.$$

*Lời giải.* Tất cả các bất đẳng thức (BĐT) được dùng trong bài là bất đẳng thức Cauchy cho hai số thực dương. Ta có:
$$\begin{aligned}
\frac{x^2}{\sqrt{ab(a + 2c)(b + 2c)} } &= \frac{x^2}{\sqrt{(a^2 + 2ac)(b^2 + 2bc)} } \\
&\ge \frac{x^2}{\sqrt{(a^2 + a^2 + c^2)(b^2 + b^2 + c^2)} } \\
&\ge \frac{x^2}{\frac{1}{2}(2a^2 + c^2 + 2b^2 + c^2)} = \frac{x^2}{a^2 + b^2 + c^2}.
\end{aligned}$$
Tương tự:
$$\frac{y^2}{\sqrt{bc(b + 2a)(c + 2a)} } \ge \frac{y^2}{a^2 + b^2 + c^2}, \qquad \frac{z^2}{\sqrt{ca(c + 2b)(a + 2b)} } \ge \frac{z^2}{a^2 + b^2 + c^2}.$$
Cộng theo vế ba BĐT trên ta suy ra:
$$\frac{x^2}{\sqrt{ab(a + 2c)(b + 2c)} } + \frac{y^2}{\sqrt{bc(b + 2a)(c + 2a)} } + \frac{z^2}{\sqrt{ca(c + 2b)(a + 2b)} } \ge \frac{x^2 + y^2 + z^2}{a^2 + b^2 + c^2} = 1$$
(vì $x^2 + y^2 + z^2 = a^2 + b^2 + c^2$ do $(x, y, z)$ là một hoán vị của $(a, b, c)$). Đẳng thức xảy ra khi và chỉ khi $a = b = c$.

*Nhận xét.* Rất nhiều bạn học sinh từ khắp các tỉnh thành gửi lời giải đúng (Phú Thọ, Sơn La, Hưng Yên, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Quảng Trị, Thừa Thiên Huế, Đà Nẵng, Bình Định, TP. Hồ Chí Minh, Bà Rịa – Vũng Tàu, Sóc Trăng). — *Nguyễn Minh Đức*

---

### Bài T7/540
*Tìm tất cả các cặp số nguyên tố $(p; q)$ thỏa mãn*
$$p^3 - 127 = q^6 - 121q^3.$$

*Lời giải (của bạn Trần Minh Hoàng, 9E, THCS Nguyễn Trãi, Nghi Xuân, Hà Tĩnh).* Ta có kết quả quen thuộc: *Với mọi $x \in \mathbb{Z}$ thì $x^3 \equiv 0; 1; -1 \pmod{9}$.*

Thật vậy:
- Với $x = 3k\ (k \in \mathbb{Z})$ thì $x^3 = 27k^3 \equiv 0 \pmod{9}$.
- Với $x = 3k + 1\ (k \in \mathbb{Z})$ thì $x^3 = 9M + 1 \equiv 1 \pmod{9}$.
- Với $x = 3k + 2\ (k \in \mathbb{Z})$ thì $x^3 = 9N + 8 \equiv -1 \pmod{9}$.

Xét $q = 3$ thì $p^3 = 3^6 - 121 \cdot 3^3 + 127 < 0$, vô lý. Vậy $q \neq 3$. Khi đó $3 \nmid q$. Suy ra:
$$q^3 \equiv 1; -1 \pmod{9} \Rightarrow q^6 - 121q^3 + 127 \equiv 7; 6 \pmod{9} \Rightarrow p^3 \equiv 7; 6 \pmod{9}.$$
Điều này vô lý vì $p^3 \equiv 0; 1; -1 \pmod{9}$. Vậy không tồn tại cặp số nguyên tố nào thỏa mãn bài toán.

*Nhận xét.* Hầu hết các bạn tham gia đều giải đúng theo hướng trên (Hưng Yên, Bà Rịa – Vũng Tàu, Quảng Bình, Thanh Hóa, Hà Nội). — *Trần Hữu Nam*

---

### Bài T8/540
*Cho tam giác $ABC$ và điểm $M$ trên cạnh $AB$. Đường thẳng qua $M$ và song song với $BC$ cắt $AC$ tại $N$. Đường thẳng qua $N$ và song song với $AB$ cắt $CM$ tại $I$. Chứng minh*
$$S_{IMN} \le \frac{4}{27} S_{ABC}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/figures/fig-07-t8.svg' | relative_url }}" alt="Hình vẽ bài T8/540">
</figure>

*Lời giải.* Sử dụng phương pháp diện tích và định lý Thales ta có:
$$\begin{aligned}
S_{IMN} &= \frac{IM}{CM} S_{CMN} = \frac{AN}{AC} S_{CMN} = \frac{AN}{AC} \cdot \frac{CN}{AC} S_{AMC} \\
&= \frac{AN}{AC} \cdot \frac{CN}{AC} \cdot \frac{AM}{AB} S_{ABC} = \frac{AN}{AC} \cdot \frac{CN}{AC} \cdot \frac{AN}{AC} S_{ABC} = \frac{AN^2 \cdot CN}{AC^3} S_{ABC} \quad (1).
\end{aligned}$$
Sử dụng bất đẳng thức Cauchy cho ba số dương ta thấy:
$$AN^2 \cdot CN = 4\left(\frac{AN}{2}\right)\left(\frac{AN}{2}\right) CN \le 4\left(\frac{\frac{AN}{2} + \frac{AN}{2} + CN}{3}\right)^3 = \frac{4}{27} AC^3 \quad (2).$$
Từ $(1)$ và $(2)$ suy ra bất đẳng thức cần chứng minh: $S_{IMN} \le \dfrac{4}{27} S_{ABC}$. Đẳng thức xảy ra khi và chỉ khi $AN = 2CN$, hay $AM = 2MB$.

*Nhận xét.* Một số bạn đã sử dụng công cụ đạo hàm để giải bài toán này. Nhiều bạn có lời giải tốt (Hà Nội, Hưng Yên, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Bình Định, Phú Yên, Bà Rịa – Vũng Tàu, TP. Hồ Chí Minh). — *Hồ Quang Vinh*

---

### Bài T9/540
*Cho tam giác $ABC$ có $AB = c,\ BC = a,\ CA = b$. Gọi $I$ là tâm đường tròn nội tiếp tam giác $ABC$. Chứng minh rằng*
$$IA^2 + IB^2 + IC^2 \le \frac{a^3 + b^3 + c^3}{a + b + c} \quad (1).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/figures/fig-07-t9.svg' | relative_url }}" alt="Hình vẽ bài T9/540">
</figure>

*Lời giải (của Nguyễn Thị Thu Phương, Trần Minh Hoàng và một số bạn khác).* Giả sử đường tròn nội tiếp tâm $I$ tiếp xúc với các cạnh $BC, AC, AB$ tương ứng tại các điểm $D, E, F$. Kí hiệu $r = ID = IE = IF$, $S$ là diện tích, $p$ là nửa chu vi tam giác. Ta có $S = \sqrt{p(p - a)(p - b)(p - c)} = pr$.

Vì $AE = AF,\ BD = BF,\ CD = CE$ nên:
$$p - a = \frac{a + b + c}{2} - a = \frac{b + c - a}{2} = \frac{AE + EC + AF + BF - BD - CD}{2} = AE.$$
Áp dụng định lí Pythagoras cho tam giác $AIE$:
$$\begin{aligned}
IA^2 &= IE^2 + AE^2 = r^2 + (p - a)^2 = \left(\frac{S}{p}\right)^2 + (p - a)^2 \\
&= (p - a)\frac{(p - a)p + (p - b)(p - c)}{p} = (p - a)\frac{2p^2 - p(a + b + c) + bc}{p} = \frac{(p - a)bc}{p}.
\end{aligned}$$
Tương tự: $IB^2 = \dfrac{(p - b)ac}{p};\ IC^2 = \dfrac{(p - c)ab}{p}$. Suy ra:
$$IA^2 + IB^2 + IC^2 = \frac{(p - a)bc + (p - b)ac + (p - c)ab}{p} = \frac{(b + c - a)bc + (a + c - b)ac + (a + b - c)ab}{a + b + c}.$$
Vậy bất đẳng thức $(1)$ tương đương với:
$$(b + c - a)bc + (a + c - b)ac + (a + b - c)ab \le a^3 + b^3 + c^3 \Leftrightarrow (b + c - a)(a + c - b)(a + b - c) \le abc \quad (2).$$
Đặt $x = p - a,\ y = p - b,\ z = p - c$. Khi ấy $a = y + z,\ b = x + z,\ c = x + y$ và $b + c - a = 2x,\ a + c - b = 2y,\ a + b - c = 2z$. Khi ấy $(2) \Leftrightarrow 8xyz \le (y + z)(x + z)(x + y)$. BĐT này hiển nhiên đúng vì $y + z \ge 2\sqrt{yz},\ x + z \ge 2\sqrt{xz},\ y + x \ge 2\sqrt{yx}$.

*Nhận xét.* Nhiều bạn gửi bài giải đúng với các cách giải khác nhau (Bà Rịa – Vũng Tàu, Bình Định, Hà Tĩnh, Hưng Yên, Phú Yên, Quảng Bình, Sóc Trăng, Thanh Hóa, TP. Hồ Chí Minh, Thừa Thiên Huế). — *Tạ Duy Phượng*

---

### Bài T10/540
*Cho $p$ là số nguyên tố dạng $2^{2^n} + 1$ ($n \in \mathbb{N},\ n \ge 1$). Đặt $S = 3 + 3^2 + \ldots + 3^{p-2}$. Chứng minh rằng:*
1. *Với mọi $h$ nguyên dương, $h < p$ và $h$ không là ước của $p - 1$ thì $3^h + 1$ không chia hết cho $p$.*
2. *$S + 1 \vdots p$.*

*Lời giải (dựa theo lời giải của bạn Nguyễn Thị Thu Phương, 12 Toán 2, THPT chuyên Võ Nguyên Giáp, Quảng Bình).*

1. Trước hết ta có nhận xét sau:
   **Nhận xét.** *Cấp của $3 \pmod{p}$ bằng $p - 1$, tức là $\operatorname{ord}_p(3) = p - 1$.*

   *Chứng minh nhận xét.* Ta có $p = 2^{2^n} + 1 \equiv -1 \pmod{3}$, do đó $(p, 3) = 1$. Theo tiêu chuẩn Euler:
   $$3^{\frac{p-1}{2} } \equiv \left(\frac{3}{p}\right) \pmod{p} \quad (1), \qquad p^{\frac{3-1}{2} } \equiv \left(\frac{p}{3}\right) \pmod{3} \Rightarrow \left(\frac{p}{3}\right) = -1 \quad (2).$$
   Theo luật tương hỗ Gauss ta có:
   $$\left(\frac{3}{p}\right)\left(\frac{p}{3}\right) = (-1)^{\frac{p-1}{2}\cdot\frac{3-1}{2} } = (-1)^{\frac{p-1}{2} } = 1 \quad (3).$$
   Từ $(1), (2), (3)$ suy ra $3^{\frac{p-1}{2} } \equiv -1 \pmod{p}$ $(4)$. Theo định lý Fermat nhỏ: $3^{p-1} = 3^{2^{2^n} } \equiv 1 \pmod{p}$ $(5)$.
   Đặt $k = \operatorname{ord}_p(3)$. Từ $(5)$ suy ra $k \mid 2^{2^n} \Rightarrow k = 2^t\ (t \le 2^n)$. Nếu $t \le 2^n - 1$ thì $k \mid 2^{2^n - 1} = \dfrac{p-1}{2} \Rightarrow 3^{\frac{p-1}{2} } \equiv 1 \pmod{p}$, mâu thuẫn với $(4)$. Vậy $t = 2^n \Rightarrow k = p - 1$. Nhận xét được chứng minh.

   **Trở lại bài toán:** Giả sử trái lại $3^h + 1$ chia hết cho $p$. Ta có $3^h \equiv -1 \pmod{p} \Rightarrow 3^{2h} \equiv 1 \pmod{p} \Rightarrow (p - 1) \mid 2h \Rightarrow 2h = r(p - 1)$. Nếu $r \ge 3 \Rightarrow 2p > 2h \ge 3p - 3 \Rightarrow 3 > p$, vô lý. Vậy $r = 2 \Rightarrow p - 1 = h$ hoặc $r = 1 \Rightarrow p - 1 = 2h$. Khi đó $h$ là ước của $p - 1$, trái giả thiết.

2. Ta có $S + 1 = \dfrac{3^{p-1} - 1}{2} \Rightarrow 2(S + 1) = 3^{p-1} - 1 \equiv 0 \pmod{p}$. Vậy $2(S + 1)$ chia hết cho $p$. Vì $p$ lẻ nên suy ra $S + 1$ chia hết cho $p$.

*Nhận xét.* Số nguyên tố dạng $2^{2^n} + 1$ gọi là số nguyên tố Fermat. Chỉ có 2 bạn có lời giải tốt: Trần Minh Hoàng (Hà Tĩnh) và Nguyễn Trần Hoàng (Quảng Bình). — *Đặng Hùng Thắng*

---

### Bài T11/540
*Cho $n$ số thực $a_1, a_2, \ldots, a_n$ thỏa mãn $0 \le a_i < 1,\ \forall i = \overline{1, n},\ n \ge 2$. Tìm hằng số dương $k$ bé nhất sao cho bất đẳng thức sau đúng:*
$$\frac{1}{\prod_{i=1}^{n} (1 - a_i)} - \frac{\sum_{i=1}^{n} a_i}{k} + \sum_{1 \le i < j \le n} a_i a_j + \sum_{i=1}^{n} a_i^2 \ge 1 \quad (1).$$

*Lời giải (dựa theo ý tưởng của bạn Nguyễn Trần Hoàng, 12T2, THPT chuyên Võ Nguyên Giáp, Quảng Bình).* Giả sử bất đẳng thức $(1)$ luôn đúng ứng với giá trị $k$ dương nào đó. Ta chọn $a_1 = x,\ x \in [0, 1)$ và $a_2 = a_3 = \ldots = a_n = 0$. Khi đó $(1)$ có dạng:
$$\frac{1}{1 - x} - \frac{x}{k} + x^2 \ge 1 \Leftrightarrow k \ge \frac{x - 1}{x^2 - x - 1}, \quad \forall x \in [0, 1) \quad (2).$$
Xét hàm số $f(x) := \dfrac{x - 1}{x^2 - x - 1},\ \forall x \in [0, 1)$. Ta có:
$$f'(x) = \frac{-x^2 + 2x - 2}{(x^2 - x - 1)^2} < 0, \quad \forall x \in [0, 1).$$
Vậy nên $f(x)$ nghịch biến trong $[0, 1)$ và $\max_{x \in [0, 1)} f(x) = f(0) = 1$. Kết hợp với $(2)$ suy ra $k \ge 1$.

Với $k = 1$ thì vế trái của $(1)$ có dạng:
$$\frac{1}{\prod_{i=1}^{n} (1 - a_i)} - \sum_{i=1}^{n} a_i + \sum_{1 \le i < j \le n} a_i a_j + \sum_{i=1}^{n} a_i^2 = \frac{1}{\prod_{i=1}^{n} (1 - a_i)} + \sum_{i=1}^{n} (1 - a_i) - n + \sum_{1 \le i < j \le n} a_i a_j + \sum_{i=1}^{n} a_i^2.$$
Áp dụng BĐT Cauchy cho $n + 1$ số gồm $\dfrac{1}{\prod_{i=1}^{n} (1 - a_i)}$ và $n$ số $(1 - a_i)$ với $i = 1, 2, \ldots, n$, ta thu được:
$$\frac{1}{\prod_{i=1}^{n} (1 - a_i)} + \sum_{i=1}^{n} (1 - a_i) - n + \sum_{1 \le i < j \le n} a_i a_j + \sum_{i=1}^{n} a_i^2 \ge (n + 1) - n + \sum_{1 \le i < j \le n} a_i a_j + \sum_{i=1}^{n} a_i^2 \ge 1.$$
Vậy $k = 1$ là hằng số dương nhỏ nhất thỏa mãn các điều kiện bài toán. — *Nguyễn Văn Mậu*

---

### Bài T12/540
*Cho tam giác $ABC$, $I$ là tâm đường tròn nội tiếp. Điểm $D$ thuộc $BC$. $K$ là giao điểm của đường thẳng qua $D$ vuông góc với $IB$ và phân giác ngoài của góc $\widehat{BAC}$. $L$ là giao điểm của đường thẳng qua $D$ vuông góc với $IC$ và phân giác ngoài của góc $\widehat{BAC}$. Các điểm $P, Q$ theo thứ tự thuộc $IB, IC$ sao cho $\widehat{PDQ} = 90^\circ$. Chứng minh $KQ \perp LP$.*

#### Lời giải 1 *(của bạn Nguyễn Duy Phước, SV ĐHSP Huế, Thừa Thiên Huế)*
<figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/figures/fig-07-t12-1.svg' | relative_url }}" alt="Hình vẽ Lời giải 1 bài T12/540">
</figure>

Gọi $E, F$ theo thứ tự là giao điểm của $DL, DK$ và $AC, AB$; $(P)$ là đường tròn tâm $P$ bán kính $PD$; $(Q)$ là đường tròn tâm $Q$ bán kính $QD$. Đương nhiên $F, E$ theo thứ tự thuộc $(P), (Q)$.

Dễ thấy:
$$(KA, KD) \equiv (IA, IB) \equiv \frac{\pi}{2} + (CA, CI) \equiv (CI, ED) + (EA, CI) \equiv (EA, ED) \pmod{\pi}.$$
Do đó $A, K, D, E$ cùng thuộc một đường tròn. Tương tự, $A, L, D, F$ cùng thuộc một đường tròn.

Vậy, chú ý rằng $\widehat{PDQ} = 90^\circ$, theo định lí Pythagore, ta có:
$$\begin{aligned}
KP^2 - PQ^2 + LQ^2 &= (KP^2 - DP^2) + (LQ^2 - DQ^2) = \mathcal{P}_{K/(P)} + \mathcal{P}_{L/(Q)} \\
&= \overline{KD}\cdot\overline{KF} + \overline{LD}\cdot\overline{LE} = \overline{KA}\cdot\overline{KL} + \overline{LA}\cdot\overline{LK} = (\overline{KA} - \overline{LA})\overline{KL} = KL^2.
\end{aligned}$$
Do đó $KP^2 - KL^2 = QP^2 - QL^2$. Từ đó, theo định lí bốn điểm, suy ra $KQ \perp LP$.

#### Lời giải 2
Ta cần có một bổ đề.

**Bổ đề.** *Cho tam giác $ABC$, $I$ là tâm đường tròn nội tiếp. Điểm $D$ thuộc $BC$. $K$ là giao điểm của đường thẳng qua $D$ vuông góc với $IB$ và phân giác ngoài của góc $\widehat{BAC}$. $L$ là giao điểm của đường thẳng qua $D$ vuông góc với $IC$ và phân giác ngoài của góc $\widehat{BAC}$. $U, V$ theo thứ tự là tâm đường tròn nội tiếp các tam giác $ABD, ACD$. Khi đó $KV \perp LU$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/figures/fig-07-t12-2.svg' | relative_url }}" alt="Hình vẽ Bổ đề bài T12/540">
</figure>

*Chứng minh.* Dễ thấy $(KA, KD) \equiv (IA, IB) \equiv \dfrac{\pi}{2} + (CA, CI) \equiv \dfrac{\pi}{2} + (CA, CV) \equiv (VA, VD) \pmod{\pi}$. Do đó $A, U, D, K$ cùng thuộc một đường tròn. Tương tự $A, V, D, L$ cùng thuộc một đường tròn. Vậy, chú ý rằng $DU \perp DV$, ta có:
$$(KV, LU) \equiv (KV, KA) + (LA, LU) \equiv (DV, DA) + (DA, DU) \equiv (DV, DU) \equiv \frac{\pi}{2} \pmod{\pi}.$$
Điều đó có nghĩa là $KV \perp LU$.

**Trở lại bài toán trên.** Gọi $U, V$ theo thứ tự là tâm đường tròn nội tiếp các tam giác $ABD, ACD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/figures/fig-07-t12-3.svg' | relative_url }}" alt="Hình vẽ Lời giải 2 bài T12/540">
</figure>

Vì $DP \perp DQ;\ DU \perp DV$ nên $\overrightarrow{DQ}\cdot\overrightarrow{DP} = 0 = \overrightarrow{DV}\cdot\overrightarrow{DU}$.
Vì $DK \perp PU;\ DL \perp QV$ nên theo định lí hình chiếu, ta có:
$$\overrightarrow{DK}\cdot\overrightarrow{DP} = \overrightarrow{DK}\cdot\overrightarrow{DU}; \qquad \overrightarrow{DQ}\cdot\overrightarrow{DL} = \overrightarrow{DV}\cdot\overrightarrow{DL}.$$
Vậy, theo bổ đề trên, ta có:
$$\begin{aligned}
\overrightarrow{KQ}\cdot\overrightarrow{LP} &= (\overrightarrow{DQ} - \overrightarrow{DK})(\overrightarrow{DP} - \overrightarrow{DL}) \\
&= \overrightarrow{DQ}\cdot\overrightarrow{DP} - \overrightarrow{DQ}\cdot\overrightarrow{DL} - \overrightarrow{DK}\cdot\overrightarrow{DP} + \overrightarrow{DK}\cdot\overrightarrow{DL} \\
&= \overrightarrow{DV}\cdot\overrightarrow{DU} - \overrightarrow{DV}\cdot\overrightarrow{DL} - \overrightarrow{DK}\cdot\overrightarrow{DU} + \overrightarrow{DK}\cdot\overrightarrow{DL} \\
&= (\overrightarrow{DV} - \overrightarrow{DK})(\overrightarrow{DU} - \overrightarrow{DL}) = \overrightarrow{KV}\cdot\overrightarrow{LU} = 0.
\end{aligned}$$
Điều đó có nghĩa là $KQ \perp LP$.

*Nhận xét.* Bài toán khá khó, có 4 bạn tham gia giải: Trần Minh Hoàng (Hà Tĩnh), Nguyễn Thị Thu Phương, Nguyễn Trần Hoàng (Quảng Bình) và Phạm Nguyên Khang (Sóc Trăng). — *Nguyễn Minh Hà*

---

### Bài L1/540 (Vật lý)
*Một con lắc lò xo gồm vật nhỏ khối lượng $m = 0{,}2\text{ kg}$, lò xo nhẹ có độ cứng $k = 20\text{ N/m}$ được đặt trên mặt phẳng nằm ngang. Hệ số ma sát trượt giữa vật và mặt phẳng nằm ngang là $\mu = 0{,}01$. Từ vị trí lò xo không bị biến dạng, truyền cho vật vận tốc ban đầu có độ lớn $v_0 = 1\text{ m/s}$ dọc theo trục lò xo. Con lắc dao động tắt dần trong giới hạn đàn hồi của lò xo (lấy $g = 10\text{ m/s}^2$). Độ lớn lực đàn hồi cực đại của lò xo trong quá trình dao động bằng bao nhiêu?*

*Lời giải.* Khi lực đàn hồi đạt giá trị cực đại độ biến dạng của lò xo là $\Delta l = A$. Mặt khác độ giảm cơ năng bằng công của lực ma sát nên ta có:
$$W_0 - W_t = A_{ms} \Leftrightarrow -\mu mg \Delta l = \frac{k \Delta l^2}{2} - \frac{mv^2}{2}.$$
Thay số: $-0{,}01 \cdot 0{,}2 \cdot 10 A = \dfrac{20 A^2}{2} - \dfrac{0{,}2 \cdot 1^2}{2} \Rightarrow 10A^2 + 0{,}02A - 0{,}1 = 0 \Rightarrow A \approx 0{,}099\text{ m}$.

$$F_{\text{đhmax} } = kA = 20 \cdot 0{,}099 = 1{,}98\text{ N}.$$

*Nhận xét.* Chúc mừng bạn duy nhất có lời giải đúng: Lê Đình Minh Quân (12CT, THPT Gia Định, TP. Hồ Chí Minh). — *Đinh Thị Thái Quỳnh*

---

### Bài L2/540 (Vật lý)
*Đặt điện áp $u_1 = 100\cos(100\pi t)\text{ (V)}$ vào hai đầu cuộn cảm thuần $L$ thì cường độ dòng điện tức thời chạy qua cuộn cảm là $i_1$. Đặt điện áp $u_2 = 120\cos\left(100\pi t - \dfrac{\pi}{2}\right)\text{ (V)}$ vào hai đầu tụ điện $C$ thì cường độ dòng điện tức thời chạy qua tụ điện là $i_2$. Mối quan hệ về giá trị tức thời giữa cường độ dòng điện qua hai mạch trên là $4i_1^2 + 9i_2^2 = 64\text{ (A}^2\text{)}$. Khi mắc cuộn cảm nối tiếp với tụ điện rồi mắc vào điện áp $u_3 = 80\cos(100\pi t)\text{ (V)}$ thì điện áp cực đại giữa hai bản tụ điện là bao nhiêu?*

*Lời giải.* Ta có $i_1 = I_{01}\cos\left(100\pi t - \dfrac{\pi}{2}\right)$ *(nguyên văn tạp chí in $+\dfrac{\pi}{2}$)* với $I_{01} = \dfrac{100}{Z_L}$; $i_2 = I_{02}\cos(100\pi t)$ với $I_{02} = \dfrac{120}{Z_C}$.

Theo bài ra: $4i_1^2 + 9i_2^2 = 64 \Rightarrow \dfrac{2^2 i_1^2}{8^2} + \dfrac{3^2 i_2^2}{8^2} = 1$ $(1)$. Mặt khác $\dfrac{i_1^2}{I_{01}^2} + \dfrac{i_2^2}{I_{02}^2} = 1$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $I_{01} = 4\text{ A} \Rightarrow Z_L = 25\,\Omega;\ I_{02} = \dfrac{8}{3}\text{ A} \Rightarrow Z_C = 45\,\Omega$.

Điện áp cực đại giữa 2 bản tụ điện khi tụ điện và cuộn cảm mắc nối tiếp nhau bằng:
$$U_{0C} = I_0 Z_C = \frac{U_0}{|Z_L - Z_C|} Z_C = \frac{80}{|25 - 45|} \cdot 45 = 180\text{ V}.$$

*Nhận xét.* Rất tiếc là không có bạn nào tham gia giải bài này. — *Nguyễn Xuân Quang*
