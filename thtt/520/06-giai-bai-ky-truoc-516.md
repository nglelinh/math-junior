---
layout: thtt_article
title: "Giải bài kỳ trước (T1/516 – T12/516, L1/516 – L2/516)"
slug: "06-giai-bai-ky-truoc-516"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 520
month: 10
year: 2020
magazine_pages: "22–30"
pages: "22–30"
lang: vi
permalink: /thtt/520/06-giai-bai-ky-truoc-516/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/520/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/516

**Đề bài.** Cho $A = \dfrac{1}{1!\cdot 3} + \dfrac{1}{2!\cdot 4} + \dfrac{1}{3!\cdot 5} + \dots + \dfrac{1}{(n-2)!\cdot n}$ trong đó $n! = 1\cdot 2\cdot 3\cdots n$ với $n \in \mathbb{N}$ và $n \ge 3$. Chứng tỏ rằng $A < \dfrac{1}{2}$.

**Lời giải.** Với mỗi số nguyên $m \ge 3$ ta thấy:
$$\frac{1}{(m-2)!\cdot m} = \frac{m-1}{(m-2)!(m-1)m} = \frac{m-1}{m!} = \frac{1}{(m-1)!} - \frac{1}{m!}.$$
Cho $m$ lần lượt các giá trị $3, 4, 5, \dots, n-1, n$ ta có:
$$\begin{aligned}
A &= \frac{1}{1!\cdot 3} + \frac{1}{2!\cdot 4} + \frac{1}{3!\cdot 5} + \dots + \frac{1}{(n-2)!\cdot n} \\
&= \frac{1}{2!} - \frac{1}{3!} + \frac{1}{3!} - \frac{1}{4!} + \frac{1}{4!} - \frac{1}{5!} + \dots + \frac{1}{(n-1)!} - \frac{1}{n!} \\
&= \frac{1}{2} - \frac{1}{n!} < \frac{1}{2}.
\end{aligned}$$

*Nhận xét.* Có 8 bạn học sinh giải đúng bài này đến từ Vĩnh Phúc, Hà Nội, Nghệ An, Quảng Trị và Quảng Ngãi. — **Nguyễn Việt Hải**

---

## Bài T2/516

*(Bản in ghi nhầm T2.216)*

**Đề bài.** Chứng minh rằng số $a = 27 \cdot 7^n + 2021$ không thể là tích của $m$ số tự nhiên liên tiếp ($m \in \mathbb{N}, m \ge 2$) với mọi số tự nhiên $n$ chia hết cho $4$.

**Lời giải.** Ta có $a = 27 \cdot 7^n + 2021$. Giả sử $a$ là tích của $m$ số tự nhiên liên tiếp ($m \in \mathbb{N}, m \ge 2$).

Khi đó nếu $m \ge 3$ thì $a \;\vdots\; 3$ (vì trong tích có chứa $3$ thừa số là $3$ số tự nhiên liên tiếp thì tích đó chia hết cho $3$). Mà $a = 27 \cdot 7^n + 2021 \not\vdots\; 3$ do $27 \cdot 7^n \;\vdots\; 3$ nhưng $2021 \not\vdots\; 3$ (vô lý). Suy ra $m = 2$.

Vì $n$ chia hết cho $4$ nên $n = 4k \; (k \in \mathbb{N})$, do đó $7^n$ có tận cùng là $1$, suy ra $a = 27 \cdot 7^n + 2021$ có tận cùng là $8$. Mà tích của $2$ số tự nhiên liên tiếp lại không có tận cùng là $8$, điều này dẫn tới sự vô lý.

Vậy số $a = 27 \cdot 7^n + 2021$ không thể là tích của $m$ số tự nhiên liên tiếp ($m \in \mathbb{N}, m \ge 2$) với mọi số tự nhiên $n$ chia hết cho $4$.

*Nhận xét.* Một số bạn đưa ra nhận xét: tích của $m$ số tự nhiên liên tiếp ($m \ge 2$) không thể có tận cùng bằng $8$, mà $a$ có tận cùng là $8$ nên dẫn tới điều phải chứng minh. Nhận xét này cần chứng minh: với $m = 2$ tích tận cùng là $0, 2, 4, 6$; với $m = 3$ tận cùng là $0, 4, 6$; với $m = 4$ tận cùng là $0, 4$; với $m \ge 5$ tận cùng là $0$. Có 15 bạn học sinh từ Phú Thọ, Vĩnh Phúc, Hà Nội, Hưng Yên, Nghệ An, Hà Tĩnh, Quảng Ngãi, Quảng Trị và Sóc Trăng gửi lời giải đúng. — **Trần Hữu Nam**

---

## Bài T3/516

**Đề bài.** Cho $a, b, c, d$ là các số thực dương thỏa mãn $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} + \dfrac{1}{d} = 4$. Chứng minh rằng
$$2(a+b+c+d) - 4 \ge \sqrt[3]{\frac{a^3+b^3}{2}} + \sqrt[3]{\frac{b^3+c^3}{2}} + \sqrt[3]{\frac{c^3+d^3}{2}} + \sqrt[3]{\frac{d^3+a^3}{2}}.$$

**Lời giải.** Trước hết ta chứng minh BĐT sau: Với $x, y$ là các số thực dương thì
$$\sqrt[3]{\frac{x^3+y^3}{2}} \le \frac{x^2+y^2}{x+y} \quad (*).$$
Thật vậy, áp dụng BĐT Cauchy cho ba số, ta có:
$$\begin{aligned}
\sqrt[3]{\frac{x^3+y^3}{2}} &= \sqrt[3]{\frac{(x+y)(x^2-xy+y^2)}{2}} = \sqrt[3]{\frac{x+y}{2}\cdot\frac{2(x^2-xy+y^2)}{x+y}\cdot\frac{x+y}{2}} \\
&\le \frac{1}{3}\left(\frac{x+y}{2} + \frac{2(x^2-xy+y^2)}{x+y} + \frac{x+y}{2}\right) \\
&= \frac{1}{3}\left(x+y + \frac{2(x+y)^2}{x+y} - \frac{6xy}{x+y}\right) \\
&= \frac{1}{3}\left(3(x+y) - \frac{6xy}{x+y}\right) = x+y - \frac{2xy}{x+y} = \frac{x^2+y^2}{x+y}.
\end{aligned}$$
Từ đó suy ra BĐT $(*)$, đẳng thức xảy ra khi $x = y$.

Trở lại bài toán T3/516. Áp dụng $(*)$ ta có:
$$\begin{aligned}
\sqrt[3]{\frac{a^3+b^3}{2}} + \sqrt[3]{\frac{b^3+c^3}{2}} + \sqrt[3]{\frac{c^3+d^3}{2}} + \sqrt[3]{\frac{d^3+a^3}{2}} &\le \frac{a^2+b^2}{a+b} + \frac{b^2+c^2}{b+c} + \frac{c^2+d^2}{c+d} + \frac{d^2+a^2}{d+a} \\
&= a+b - \frac{2ab}{a+b} + b+c - \frac{2bc}{b+c} + c+d - \frac{2cd}{c+d} + d+a - \frac{2da}{d+a} \\
&= 2(a+b+c+d) - 2\left(\frac{ab}{a+b} + \frac{bc}{b+c} + \frac{cd}{c+d} + \frac{da}{d+a}\right) \quad (1).
\end{aligned}$$
Mặt khác, áp dụng BĐT $\dfrac{1}{x} + \dfrac{1}{y} \ge \dfrac{4}{x+y}$ (với $x, y > 0$) và kết hợp với $\dfrac{1}{a}+\dfrac{1}{b}+\dfrac{1}{c}+\dfrac{1}{d} = 4$ ta có:
$$\frac{ab}{a+b} + \frac{bc}{b+c} + \frac{cd}{c+d} + \frac{da}{d+a} = \left(\frac{1}{\frac{1}{a}+\frac{1}{b}} + \frac{1}{\frac{1}{c}+\frac{1}{d}}\right) + \left(\frac{1}{\frac{1}{b}+\frac{1}{c}} + \frac{1}{\frac{1}{d}+\frac{1}{a}}\right) \ge \frac{8}{\frac{1}{a}+\frac{1}{b}+\frac{1}{c}+\frac{1}{d}} = 2.$$
Do đó:
$$2(a+b+c+d) - 2\left(\frac{ab}{a+b} + \frac{bc}{b+c} + \frac{cd}{c+d} + \frac{da}{d+a}\right) \le 2(a+b+c+d) - 4 \quad (2).$$
Từ (1) và (2) suy ra BĐT cần chứng minh. Đẳng thức xảy ra khi $a = b = c = d = 1$.

*Nhận xét.* Đa số các bạn gửi bài đều tìm ra kết quả và cách làm tương tự; tuyên dương các bạn ở Hưng Yên, Sóc Trăng, Hà Nội, Bắc Ninh và Tây Ninh. — **Phạm Thị Bạch Ngọc**

---

## Bài T4/516

**Đề bài.** Cho $\triangle ABC$ nhọn. Bên ngoài tam giác đó vẽ $\triangle ACE$ đều và $\triangle ABD$ cân có $\widehat{ABD} = 120^\circ$. Chứng minh rằng $4$ điểm $B, C$, trung điểm $I$ của $DE$ và giao điểm $F \; (F \ne E)$ của $DE$ và đường tròn ngoại tiếp $\triangle ACE$ cùng thuộc một đường tròn.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/520/figures/art06-fig1-t4-516.svg' | relative_url }}" alt="Hình vẽ lời giải bài T4/516">
</figure>

**Lời giải.** Gọi $M, N$ lần lượt là trung điểm của $CD$ và $BC$. Ta có:
$$MN \parallel BD, \quad MN = \frac{1}{2}BD = \frac{1}{2}AB, \qquad \text{và} \qquad MI \parallel CE, \quad MI = \frac{1}{2}CE = \frac{1}{2}AC.$$
Suy ra:
$$(MN, MI) = (DB, CE) = (DB, AB) + (AB, AC) + (AC, CE) = (AB, AC).$$
Từ đó $\triangle ABC \sim \triangle MNI$ (c.g.c), suy ra $IN = \dfrac{1}{2}BC$, dẫn tới $\widehat{BIC} = 90^\circ$ $(1)$.

- Tứ giác $AECF$ nội tiếp nên $\widehat{AFC} = 180^\circ - \widehat{AEC} = 120^\circ$ và $\widehat{AFE} = \widehat{ACE} = 60^\circ$.
Suy ra $\widehat{AFD} = 120^\circ = \widehat{ABD} \Rightarrow$ tứ giác $AFBD$ nội tiếp. Ta có $\widehat{AFB} = 180^\circ - \widehat{ADB} = 150^\circ$.
Vậy $\widehat{BFC} = 360^\circ - \widehat{AFB} - \widehat{AFC} = 90^\circ$ $(2)$.

Từ (1) và (2) suy ra bốn điểm $B, C, I, F$ thuộc đường tròn đường kính $BC$.

*Nhận xét.* Tuyên dương các bạn có lời giải tốt đến từ TP. Hồ Chí Minh, Hà Nội, Hà Tĩnh, Nghệ An, Hưng Yên và Quảng Trị. — **Nguyễn Thanh Hồng**

---

## Bài T5/516

**Đề bài.** Cho đa thức $f(x) = x^2 + bx + c$. Chứng minh rằng nếu phương trình $f(x) = x$ có hai nghiệm phân biệt và $b^2 - 2b - 3 > 4c$ thì phương trình $f[f(x)] = x$ có bốn nghiệm phân biệt.

**Lời giải.** Ta có:
$$\begin{aligned}
f[f(x)] - x &= f^2(x) + bf(x) + c - x \\
&= f(x)[f(x)-x] + x[f(x)-x] + b[f(x)-x] + x^2 + bx + c - x \\
&= [f(x)-x][f(x) + x + b + 1].
\end{aligned}$$
Do đó:
$$f[f(x)] = x \Leftrightarrow \left[\begin{aligned} f(x) &= x \\ f(x) + x + b + 1 &= 0 \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} x^2 + (b-1)x + c &= 0 & (1) \\ x^2 + (b+1)x + b + c + 1 &= 0 & (2) \end{aligned}\right.$$
Theo giả thiết, PT(1) có hai nghiệm phân biệt. PT(2) có $\Delta = (b+1)^2 - 4(b+c+1) = b^2 - 2b - 4c - 3 > 0$ (theo giả thiết), nên PT(2) cũng có hai nghiệm phân biệt.

Ta sẽ chứng minh các PT(1) và (2) không có nghiệm chung. Thật vậy, giả sử hai phương trình này có nghiệm chung $x_0$ thì:
$$\begin{cases} x_0^2 + (b-1)x_0 + c = 0 & (3) \\ x_0^2 + (b+1)x_0 + b + c + 1 = 0 & (4) \end{cases}$$
Trừ theo vế của (4) cho (3), ta được $2x_0 + b + 1 = 0 \Leftrightarrow x_0 = -\dfrac{b+1}{2}$. Thay vào (3) có:
$$\frac{(b+1)^2}{4} - \frac{b^2-1}{2} + c = 0 \Leftrightarrow -b^2 + 2b + 3 + 4c = 0.$$
Điều này trái với giả thiết $b^2 - 2b - 3 > 4c$. Do đó các PT(1) và (2) không có nghiệm chung. Vậy phương trình $f[f(x)] = x$ có bốn nghiệm phân biệt. Bài toán được chứng minh.

*Nhận xét.* Trong đầu bài đã in nhầm $b^2-2b-3 > 4c$ thành $b^2-2b-3 \ge 4c$; khi dấu bằng xảy ra thì phương trình $f[f(x)] = x$ chỉ có $2$ nghiệm phân biệt. Tuyên dương hai bạn ở Sóc Trăng và Quảng Trị có lời giải tốt. — **Nguyễn Anh Dũng**

---

## Bài T6/516

**Đề bài.** Cho đa thức $f(x) = 3x^2 + 8x + 4$. Tìm hệ số của $x^4$ trong khai triển thành đa thức của biểu thức $g(x) = f(f(f(f(x))))$.

**Lời giải.** Để cho gọn ta kí hiệu $f_n(x) = \underbrace{f(f(\dots f(x)\dots))}_{n}$. Ta có:
$$f(x) = 3x^2 + 8x + 4 = \frac{1}{3}(3x+4)^2 - \frac{4}{3}.$$
Suy ra $3f(x) + 4 = (3x+4)^2$ $(1)$. Do đó:
$$3g(x) + 4 = 3f_4(x) + 4 = (3f_3(x)+4)^2 = (3f_2(x)+4)^4 = (3f(x)+4)^8 = (3x+4)^{16},$$
suy ra $g(x) = \dfrac{1}{3}(3x+4)^{16} - \dfrac{4}{3}$.

Bởi vậy hệ số của $x^4$ trong khai triển thành đa thức của $g(x)$ bằng:
$$\frac{1}{3} \cdot C_{16}^4 \cdot 3^4 \cdot 4^{12} = \frac{16 \cdot 15 \cdot 14 \cdot 13}{4 \cdot 3 \cdot 2 \cdot 1} \cdot 3^3 \cdot 4^{12} = 3^3 \cdot 4^{13} \cdot 5 \cdot 7 \cdot 13.$$

*Nhận xét.* Kết quả của bài toán suy ra chủ yếu từ công thức lùi (1). Tuyên dương các bạn có lời giải tốt từ Hà Nội, Quảng Bình, Quảng Trị và Đồng Tháp. — **Nguyễn Minh Đức**

---

## Bài T7/516

**Đề bài.** Cho $a, b, c$ là ba số thực dương. Chứng minh rằng
$$\frac{5a+c}{b+c} + \frac{6b}{c+a} + \frac{5c+a}{a+b} \ge 9.$$

**Lời giải** *(của bạn Nguyễn Minh Khôi, 10T1, THPT chuyên Nguyễn Quang Diêu, Đồng Tháp và một số bạn khác).*

Đặt $x = a+b, \; y = b+c, \; z = c+a$. Từ đó ta suy ra được:
$$5a+c = 2x - 2y + 3z, \qquad 6b = 3x + 3y - 3z, \qquad a+5c = 2y + 3z - 2x.$$
Thay vào bất đẳng thức ban đầu, và áp dụng bất đẳng thức Cauchy cho các số trong ngoặc, ta có:
$$\begin{aligned}
\frac{2x+3z-2y}{y} + \frac{3x+3y-3z}{z} + \frac{2y+3z-2x}{x} &= -7 + \left(\frac{2x}{y}+\frac{2y}{x}\right) + \left(\frac{3z}{y}+\frac{3x}{z}+\frac{3y}{z}+\frac{3z}{x}\right) \\
&\ge -7 + 2\sqrt{\frac{2x}{y}\cdot\frac{2y}{x}} + 4\sqrt[4]{\frac{3z}{y}\cdot\frac{3x}{z}\cdot\frac{3y}{z}\cdot\frac{3z}{x}} = 9.
\end{aligned}$$

*Nhận xét.* Rất nhiều bạn học sinh trên cả nước (Đồng Tháp, Thừa Thiên Huế, Hà Tĩnh, Quảng Trị, Quảng Bình, Hưng Yên, Sóc Trăng, Hà Nội, Tây Ninh, Bắc Ninh, Cần Thơ, Tiền Giang, Đà Lạt, Bình Định, Bà Rịa – Vũng Tàu) và ở Mỹ đã gửi lời giải đúng. — **Vũ Đình Hòa**

---

## Bài T8/516

**Đề bài.** Cho $\triangle ABC$ nội tiếp đường tròn tâm $O$ có $G$ là trọng tâm, các đường trung tuyến $AA_1, BB_1, CC_1$ lần lượt cắt $(O)$ tại $A_2, B_2, C_2$. Chứng minh rằng:
$$\frac{A_1A_2}{GA_1} + \frac{B_1B_2}{GB_1} + \frac{C_1C_2}{GC_1} \ge 3.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/520/figures/art06-fig2-t8-516.svg' | relative_url }}" alt="Hình vẽ lời giải bài T8/516">
</figure>

**Lời giải.** Đặt $BC = a;\; CA = b;\; AB = c$. Sử dụng công thức đường trung tuyến ta có:
$$AA_1^2 = \frac{2(b^2+c^2)-a^2}{4}; \qquad BB_1^2 = \frac{2(c^2+a^2)-b^2}{4}; \qquad CC_1^2 = \frac{2(a^2+b^2)-c^2}{4}.$$
Mặt khác $AA_1 \cdot A_1A_2 = BA_1 \cdot CA_1$, từ đó có:
$$A_1A_2 = \frac{a^2}{2\sqrt{2(b^2+c^2)-a^2}}.$$
Tương tự:
$$B_1B_2 = \frac{b^2}{2\sqrt{2(c^2+a^2)-b^2}}; \qquad C_1C_2 = \frac{c^2}{2\sqrt{2(a^2+b^2)-c^2}}.$$
Theo tính chất trọng tâm thì:
$$GA_1 = \frac{1}{6}\sqrt{2(b^2+c^2)-a^2}; \qquad GB_1 = \frac{1}{6}\sqrt{2(c^2+a^2)-b^2}; \qquad GC_1 = \frac{1}{6}\sqrt{2(a^2+b^2)-c^2}.$$
Áp dụng BĐT Cauchy cho hai số dương ta được:
$$\frac{A_1A_2}{GA_1} = \frac{3a^2}{2(b^2+c^2)-a^2} = \frac{9a^4}{3a^2\left[2(b^2+c^2)-a^2\right]} \ge \frac{9a^4}{(a^2+b^2+c^2)^2}.$$
Tương tự: $\dfrac{B_1B_2}{GB_1} \ge \dfrac{9b^4}{(a^2+b^2+c^2)^2}$; $\dfrac{C_1C_2}{GC_1} \ge \dfrac{9c^4}{(a^2+b^2+c^2)^2}$.

Từ đó theo BĐT Schwarz:
$$\frac{A_1A_2}{GA_1} + \frac{B_1B_2}{GB_1} + \frac{C_1C_2}{GC_1} \ge \frac{9a^4+9b^4+9c^4}{(a^2+b^2+c^2)^2} \ge \frac{9(a^2+b^2+c^2)^2}{3(a^2+b^2+c^2)^2} = 3.$$
Đẳng thức xảy ra $\Leftrightarrow$ tam giác $ABC$ đều.

*Nhận xét.* Có nhiều bạn học sinh từ Hà Nội, Hưng Yên, Quảng Bình, Quảng Trị, Thừa Thiên Huế, Lâm Đồng, Đồng Tháp, Bình Định, Bà Rịa – Vũng Tàu, Cần Thơ và Mỹ gửi lời giải tốt. — **Hồ Quang Vinh**

---

## Bài T9/516

**Đề bài.** Giải hệ phương trình
$$\begin{cases} \sqrt{x^2+x+1} - \sqrt{y^2-y+1} = \sqrt{x^2+y^2-\dfrac{1}{2}} & (1) \\ 2x^3y - x^2 = \sqrt{x^4+x^2} - 2x^3y\sqrt{4y^2+1} & (2) \end{cases}$$

**Lời giải.** ĐK: $x^2 + y^2 - \dfrac{1}{2} \ge 0$ $(*)$.

**TH1:** $x = 0$. Thay $x = 0$ vào (1) ta được:
$$1 - \sqrt{y^2-y+1} = \sqrt{y^2-\frac{1}{2}} \quad (3)$$
$$\Rightarrow 1 - 2\sqrt{y^2-y+1} + y^2 - y + 1 = y^2 - \frac{1}{2} \Leftrightarrow \frac{5}{2} - y = 2\sqrt{y^2-y+1}$$
$$\Rightarrow \frac{25}{4} - 5y + y^2 = 4y^2 - 4y + 4 \Leftrightarrow 3y^2 + y - \frac{9}{4} = 0 \Leftrightarrow y_{1,2} = \frac{-1 \pm 2\sqrt{7}}{6}.$$
Thử lại chỉ có cặp $(x; y) = \left(0; \dfrac{-1+2\sqrt{7}}{6}\right)$ thỏa mãn hệ.

**TH2:** $x \ne 0$. Chia hai vế của (2) cho $x^3$ ta được:
$$(2) \Leftrightarrow 2y - \frac{1}{x} = \frac{\sqrt{x^4+x^2}}{x^3} - 2y\sqrt{4y^2+1} \Leftrightarrow 2y + 2y\sqrt{4y^2+1} = \frac{1}{x} + \frac{1}{x}\sqrt{\left(\frac{1}{x}\right)^2+1} \quad (4).$$
Hàm số $f(t) = t + t\sqrt{t^2+1}$ có $f'(t) = 1 + \sqrt{t^2+1} + \dfrac{t^2}{\sqrt{t^2+1}} > 0$ với mọi $t \in \mathbb{R}$. Từ đây và từ (4) suy ra $f(2y) = f\left(\dfrac{1}{x}\right)$. Vậy $2y = \dfrac{1}{x}$ hay $xy = \dfrac{1}{2}$.

Với điều kiện $xy = \dfrac{1}{2}$ thì:
$$(1) \Leftrightarrow \sqrt{x^2+x+1} = \sqrt{x^2+y^2-xy} + \sqrt{y^2-y+1}$$
$$\Leftrightarrow \sqrt{x^2+x+1} = \sqrt{\left(\frac{x}{2}-y\right)^2 + \left(\frac{\sqrt{3}x}{2}\right)^2} + \sqrt{\left(y-\frac{1}{2}\right)^2 + \left(\frac{\sqrt{3}}{2}\right)^2} \quad (5).$$
Đặt $\vec{u} = \left(\dfrac{x}{2}-y;\; \dfrac{\sqrt{3}x}{2}\right)$, $\vec{v} = \left(y-\dfrac{1}{2};\; \dfrac{\sqrt{3}}{2}\right)$ thì $\vec{u} + \vec{v} = \left(\dfrac{1}{2}(x-1);\; \dfrac{\sqrt{3}}{2}(x+1)\right)$. Suy ra:
$$|\vec{u}+\vec{v}| = \sqrt{\frac{1}{4}(x-1)^2 + \frac{3}{4}(x+1)^2} = \sqrt{x^2+x+1}.$$
Vậy $(5) \Leftrightarrow |\vec{u}+\vec{v}| = |\vec{u}| + |\vec{v}| \Leftrightarrow \vec{u} = k\vec{v} \; (k > 0)$ hay:
$$\frac{\dfrac{x}{2}-y}{y-\dfrac{1}{2}} = \frac{\dfrac{\sqrt{3}x}{2}}{\dfrac{\sqrt{3}}{2}} = x \Leftrightarrow x - 2y = x(2y-1) \Leftrightarrow x - y = xy = \frac{1}{2}.$$
Giải hệ $\begin{cases} x-y = \dfrac{1}{2} \\ xy = \dfrac{1}{2} \end{cases}$ ta được $(x; y) = \left(1; \dfrac{1}{2}\right)$ và $(x; y) = \left(-\dfrac{1}{2}; -1\right)$. Thử lại chỉ có $(x; y) = \left(1; \dfrac{1}{2}\right)$ là nghiệm.

Vậy $(x; y) = \left(0; \dfrac{-1+2\sqrt{7}}{6}\right)$ hoặc $\left(1; \dfrac{1}{2}\right)$.

*Nhận xét.* Sử dụng vectơ và đạo hàm là các phương pháp hiệu quả cho dạng hệ phương trình hỗn hợp này; một số bạn không thử lại nên chọn cả đáp số sai $(0; 0)$ hoặc $\left(-\frac{1}{2}; -1\right)$. Có nhiều bạn từ Bà Rịa – Vũng Tàu, Bình Định, Đồng Tháp, Hà Nội, Hưng Yên, Lâm Đồng, Quảng Bình, Quảng Trị, Sóc Trăng, Thừa Thiên Huế và Mỹ giải đúng. — **Tạ Duy Phượng**

---

## Bài T10/516

**Đề bài.** Tìm tất cả các số nguyên tố $p, q$ sao cho $p^2+1 \mid 3^q+1$ và $q^2+1 \mid 3^p+1$.

**Lời giải** *(của bạn Lạc Xuân Thịnh, 10T1, THPT chuyên Nguyễn Quang Diêu, Đồng Tháp).*

Không mất tính tổng quát ta giả sử $p \le q$.

i) Xét $p = 2$. Khi đó $5 \mid 3^q + 1$ và $q^2 + 1 \mid 10$. Từ $q^2 + 1 \mid 10$ suy ra $q = 2$ hoặc $q = 3$. Từ $5 \mid 3^q + 1$ suy ra $q = 2$. Vậy $(p; q) = (2; 2)$.

ii) Xét $p > 2$. Giả sử $r$ là ước nguyên tố lẻ bất kỳ của $p^2 + 1$. Ta có $r \mid p^2+1 \mid 3^q+1$, suy ra:
$$3^q \equiv -1 \pmod{r}, \quad \text{dẫn đến} \quad (-3)^q \equiv 1 \pmod{r}.$$
Gọi $h = \operatorname{ord}_r(-3)$, khi đó $h \mid q$ nên $h = 1$ hoặc $h = q$. Nếu $h = 1$ thì $-3 \equiv 1 \pmod{r}$ suy ra $r \mid 4$, dẫn đến $r = 2$ (loại). Vậy $h = q$. Mặt khác theo định lý Fermat nhỏ: $(-3)^{r-1} \equiv 1 \pmod{r}$. Do đó $q \mid r-1$ suy ra $r \equiv 1 \pmod{q}$ $(1)$.

Vì $p$ lẻ nên $p^2 + 1 = 2m$ với $m$ lẻ. Do $(1)$ nên $m \equiv 1 \pmod{q}$. Vậy $p^2 + 1 \equiv 2 \pmod{q}$. Từ đó $p^2 - 1$ chia hết cho $q$, suy ra $(p-1)(p+1)$ chia hết cho $q$. Vì $q$ là số nguyên tố $q \ge p > p-1$ nên $q \mid p+1$, suy ra $q \le p+1$.

Lại có $\begin{cases} p \le q \le p+1 \\ q \mid p+1 \end{cases}$ nên $q = p+1$. Mà $p$ lẻ suy ra $q$ chẵn, vô lí. Do đó $(p; q) = (2; 2)$ là nghiệm duy nhất của bài toán.

*Nhận xét.* Ngoài bạn Thịnh ra chỉ có nhóm các bạn THPT chuyên Võ Nguyên Giáp (Quảng Bình) có lời giải tốt. — **Đặng Hùng Thắng**

---

## Bài T11/516

**Đề bài.** Tìm tất cả các hàm số liên tục $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn
$$f(4xy) = f(2x^2+2y^2) + 4(x-y)^2, \quad \forall x, y \in \mathbb{R}. \quad (1)$$

**Lời giải** *(theo đa số các bạn).*

Theo (1) với $y = 0$, ta được:
$$f(0) = f(2x^2) + 4x^2, \; \forall x \in \mathbb{R} \Leftrightarrow f(2x^2) = f(0) - 4x^2, \; \forall x \in \mathbb{R}$$
hay $f(t) = c - 2t, \; \forall t \ge 0$ $(2)$, trong đó $c = f(0), \; t = 2x^2$.

Tiếp theo, cho $y = -x$, ta được:
$$f(-4x^2) = f(4x^2) + 16x^2, \; \forall x \in \mathbb{R} \Leftrightarrow f(-t) = f(t) + 4t, \; \forall t \ge 0 \quad (3),$$
trong đó $t = 4x^2$. Kết hợp (2) và (3), ta thu được:
$$f(-t) = c - 2t + 4t = c - 2(-t), \; \forall t \ge 0 \quad \text{hay} \quad f(t) = c - 2t, \; \forall t \le 0 \quad (4).$$
Từ (2) và (4) suy ra $f(t) = c - 2t, \; t \in \mathbb{R}$. Thử lại ta thấy hàm này thỏa mãn các điều kiện bài ra.

*Nhận xét.* Qua lời giải đã trình bày, ta thấy không cần dùng đến giả thiết về tính liên tục của $f(x)$. Cần chú ý thử lại để khẳng định $f(t) = c - 2t$ thỏa mãn. Tuyên dương các bạn có lời giải đúng từ Bà Rịa – Vũng Tàu, Bình Định, Cần Thơ, Đồng Tháp, Hà Nội, Thừa Thiên Huế, Quảng Bình và Sóc Trăng. — **Nguyễn Văn Mậu**

---

## Bài T12/516

**Đề bài.** Cho hình bình hành $ABCD$ có góc $\widehat{BAD}$ nhọn. Một đường thẳng $d$ thay đổi luôn đi qua $B$, cắt đoạn thẳng $CD$ tại $M$. Đường thẳng $AM$ cắt đường thẳng $BC$ tại $N$. $BM, DN$ lần lượt cắt đường tròn ngoại tiếp tam giác $CMN$ tại $K, L$ khác $M, N$. Lấy các điểm $P$ và $Q$ sao cho $PN = PK, \; PN \perp AD$, $QM = QL$ và $QM \perp AB$. Chứng minh rằng đường thẳng $PQ$ luôn đi qua một điểm cố định khi đường thẳng $d$ thay đổi quanh $B$.

**Lời giải** *(theo bạn Vũ Trung Bồn, Hà Nội).*

Ta cần có một bổ đề.

**Bổ đề.** *Nếu các tam giác $A_0B_0C_0, \; A_1B_1C_1, \; A_2B_2C_2$ đồng dạng cùng hướng và $\overrightarrow{A_0A_1} = k\overrightarrow{A_0A_2}; \; \overrightarrow{B_0B_1} = k\overrightarrow{B_0B_2}$ thì $\overrightarrow{C_0C_1} = k\overrightarrow{C_0C_2}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/520/figures/art06-fig3-t12-516-lemma.svg' | relative_url }}" alt="Hình vẽ bổ đề bài T12/516">
</figure>

*Chứng minh.* Dựng điểm $C_2'$ sao cho $\overrightarrow{C_0C_1} = k\overrightarrow{C_0C_2'}$. Vì các tam giác $A_0B_0C_0, A_1B_1C_1$ đồng dạng cùng hướng nên tồn tại (duy nhất) điểm $S$ sao cho các tam giác $SA_0A_1, SB_0B_1, SC_0C_1$ đồng dạng cùng hướng.

Từ đó, chú ý rằng $\overrightarrow{A_0A_1} = k\overrightarrow{A_0A_2};\; \overrightarrow{B_0B_1} = k\overrightarrow{B_0B_2};\; \overrightarrow{C_0C_1} = k\overrightarrow{C_0C_2'}$, suy ra các tam giác $SA_0A_2, SB_0B_2, SC_0C_2'$ đồng dạng cùng hướng. Do đó các tam giác $SA_0B_0, SA_2B_2$ đồng dạng cùng hướng và các tam giác $SA_0C_0, SA_2C_2'$ đồng dạng cùng hướng. Vậy:
$$(\overrightarrow{A_0B_0}, \overrightarrow{A_0C_0}) \equiv (\overrightarrow{A_0B_0}, \overrightarrow{A_0S}) + (\overrightarrow{A_0S}, \overrightarrow{A_0C_0}) \equiv (\overrightarrow{A_2B_2}, \overrightarrow{A_2S}) + (\overrightarrow{A_2S}, \overrightarrow{A_2C_2'}) \equiv (\overrightarrow{A_2B_2}, \overrightarrow{A_2C_2'}) \pmod{2\pi};$$
$$\frac{A_0B_0}{A_0C_0} = \frac{A_0B_0}{A_0S}\cdot\frac{A_0S}{A_0C_0} = \frac{A_2B_2}{A_2S}\cdot\frac{A_2S}{A_2C_2'} = \frac{A_2B_2}{A_2C_2'}.$$
Do đó các tam giác $A_0B_0C_0, A_2B_2C_2'$ đồng dạng cùng hướng. Từ đó, chú ý rằng các tam giác $A_0B_0C_0, A_2B_2C_2$ đồng dạng cùng hướng, suy ra $C_2' = C_2$. Kết hợp với $\overrightarrow{C_0C_1} = k\overrightarrow{C_0C_2'}$, ta có $\overrightarrow{C_0C_1} = k\overrightarrow{C_0C_2}$.

**Trở lại giải bài toán T12.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/520/figures/art06-fig4-t12-516-main.svg' | relative_url }}" alt="Hình vẽ chính bài T12/516">
</figure>

Gọi $(R)$ là đường tròn ngoại tiếp tam giác $ABD$; $(Q)$ là đường tròn tâm $Q$ và đi qua $M$; $(P)$ là đường tròn tâm $P$ và đi qua $N$; $E, F$ theo thứ tự là giao điểm thứ hai của $BM$ và $(R), (Q)$; $G$ là giao điểm thứ hai của $DN$ và $(Q)$; $MM$ là tiếp tuyến với đường tròn $(Q)$ tại $M$; $NN$ là tiếp tuyến với $(P)$ tại $N$.

Vì các bộ bốn điểm $(G, M, L, M)$, $(L, N, C, M)$ cùng thuộc một đường tròn nên:
$$(GM, CN) \equiv (GM, GL) + (LN, CN) \equiv (MM, ML) + (LM, CM) \equiv (MM, CM) \equiv 0 \pmod{\pi}.$$
Từ đó, chú ý rằng $ABCD$ là hình bình hành, suy ra $GM \parallel CN \equiv CB \parallel AD$ $(1)$.

Vì các bộ bốn điểm $(K, N, M, C)$, $(E, B, D, A)$ cùng thuộc một đường tròn và $CM \equiv AB$ nên:
$$(KN, ED) \equiv (KN, KM) + (EB, ED) \equiv (CN, CM) + (AB, AD) \equiv (CN, AD) \equiv 0 \pmod{\pi}.$$
Do đó $KN \parallel ED$ $(2)$.

Từ (1), chú ý rằng các bộ bốn điểm $(G, M, L, M)$, $(L, N, C, M)$ cùng thuộc một đường tròn và $AB \parallel CD \equiv MM$, suy ra:
$$(ED, FG) \equiv (ED, EB) + (FM, FG) \equiv (AD, AB) + (MM, MG) \equiv (AD, MG) \equiv 0 \pmod{\pi}.$$
Do đó $ED \parallel FG$ $(3)$.

Từ (1), (2) và (3), theo định lí Thales, suy ra:
$$\frac{\overline{NA}}{\overline{NM}} = \frac{\overline{ND}}{\overline{NG}} = \frac{\overline{KE}}{\overline{KF}} \quad (4).$$
Vì $CM, CN$ theo thứ tự tiếp xúc với $(Q), (P)$, bốn điểm $(M, C, K, N)$ cùng thuộc một đường tròn và $NC \equiv BC \parallel DA$; $NK \parallel DE$ nên:
$$(\overrightarrow{QM}, \overrightarrow{QF}) \equiv 2(MM, MF) \equiv 2(MC, MF) \equiv 2(MC, MK) \equiv 2(NC, NK) \equiv (\overrightarrow{PN}, \overrightarrow{PK}) \pmod{2\pi};$$
$$(\overrightarrow{PN}, \overrightarrow{PK}) \equiv 2(NN, NK) \equiv 2(NC, NK) \equiv 2(DA, DE) \equiv (\overrightarrow{RA}, \overrightarrow{RE}) \pmod{2\pi}.$$
Kết hợp với $\dfrac{QM}{QF} = \dfrac{PN}{PK} = \dfrac{RA}{RE} \; (= 1)$, suy ra các tam giác $QMF, PNK, RAE$ đồng dạng cùng hướng $(5)$. Từ (4) và (5), theo bổ đề trên, suy ra $P, Q, R$ thẳng hàng. Nói cách khác, $PQ$ luôn qua một điểm cố định (điểm $R$).

*Nhận xét.* Bài toán này thừa hai giả thiết: $\widehat{BAD}$ nhọn và $M$ thuộc đoạn $CD$. Chỉ có 4 bạn tham gia giải (Vũ Trung Bồn, Nguyễn Tiến Cường, Nguyễn Anh Tuấn, Nguyễn Duy Phước và Nguyễn Phúc Thịnh ở Mỹ). — **Nguyễn Minh Hà**

---

## Bài L1/516

**Đề bài.** Một con lắc lò xo dao động điều hòa theo phương thẳng đứng với tần số góc $10\text{ rad/s}$. Lấy mốc thế năng ở vị trí cân bằng của vật. Biết rằng khi động năng và thế năng bằng nhau thì độ lớn của lực đàn hồi và tốc độ của vật lần lượt là $1{,}5\text{ N}$ và $25\sqrt{2}\text{ cm/s}$. Biết độ cứng của lò xo $k < 20\text{ N/m}$ và $g = 10\text{ m/s}^2$. Xác định độ lớn cực đại của lực đàn hồi.

**Lời giải.** Ta có: $\omega = \sqrt{\dfrac{g}{\Delta l}} \Rightarrow \Delta l = 0{,}1\text{ m}$ *(bản in ghi nhầm $\sqrt{\Delta l/g}$)*.

Khi $W_đ = W_t$, ta có $W = 2W_t \Leftrightarrow \dfrac{1}{2}kA^2 = 2\cdot\dfrac{1}{2}kx^2 \Rightarrow x = \pm\dfrac{A\sqrt{2}}{2}$.

Suy ra lực đàn hồi:
$$F = k|x \pm \Delta l| = k\left|\frac{A\sqrt{2}}{2} \pm 0{,}1\right| = 1{,}5 \quad (1),$$
và $v = \omega\sqrt{A^2 - x^2} = 0{,}25\sqrt{2}$ $(2)$.

Từ (2) $\Rightarrow 0{,}25\sqrt{2} = 10\sqrt{A^2 - \dfrac{A^2}{2}} = \dfrac{10A}{\sqrt{2}} \Rightarrow A = 0{,}05\text{ m}$. Thay $A$ vào (1) ta có:
$$k\left|\frac{0{,}05}{\sqrt{2}} \pm 0{,}1\right| = 1{,}5 \Rightarrow k = \frac{1{,}5}{\left|\dfrac{0{,}05}{\sqrt{2}} \pm 0{,}1\right|}.$$
Tính được $k = \dfrac{1{,}5}{\left|\frac{0{,}05}{\sqrt{2}} + 0{,}1\right|} \approx 11{,}08\text{ N/m}$ (nhận vì $k < 20\text{ N/m}$); còn trường hợp dấu trừ cho $k \approx 23{,}2\text{ N/m} > 20\text{ N/m}$ (loại).

Vậy $F_{\max} = k(A + \Delta l) = 11{,}08 \cdot (0{,}05 + 0{,}1) = 1{,}66\text{ N}$.

*Nhận xét.* Chúc mừng 5 bạn có lời giải đúng đến từ Bạc Liêu, Thừa Thiên Huế, Đồng Tháp, Hà Nội và Cần Thơ. — **Đinh Thị Thái Quỳnh**

---

## Bài L2/516

**Đề bài.** Một máy biến áp có số vòng dây cuộn thứ cấp gấp $3$ lần cuộn sơ cấp. Khi đặt vào hai đầu cuộn sơ cấp một điện áp xoay chiều có giá trị hiệu dụng $U$ thì điện áp hiệu dụng ở đầu cuộn thứ cấp để hở là $2{,}5U$. Khi kiểm tra thì phát hiện có một số vòng dây cuộn thứ cấp bị quấn ngược chiều so với đa số các vòng dây của nó. Biết số vòng dây cuộn sơ cấp là $500$ vòng. Tính số vòng dây quấn ngược của cuộn thứ cấp.

**Lời giải.** Gọi $N_1, N_2$ lần lượt là số vòng dây dự định ban đầu của cuộn sơ cấp và thứ cấp: $N_2 = 3N_1$. Gọi $n$ là số vòng dây quấn ngược của cuộn thứ cấp; $n$ vòng dây quấn ngược sẽ có tác dụng như $2n$ vòng dây bị quấn thiếu. Do đó khi kiểm tra ta có:
$$\frac{N_2 - 2n}{N_1} = \frac{2{,}5U}{U} = 2{,}5 \quad \text{hay} \quad \frac{3 \cdot 500 - 2n}{500} = 2{,}5.$$
Suy ra $n = 125$ vòng.

*Nhận xét.* Chúc mừng các bạn có lời giải đúng từ Thừa Thiên Huế, Hưng Yên, Cần Thơ, Đồng Tháp và Hà Nội. — **Nguyễn Xuân Quang**
