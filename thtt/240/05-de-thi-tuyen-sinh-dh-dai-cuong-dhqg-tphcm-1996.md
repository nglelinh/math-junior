---
layout: thtt_article
title: "Đề thi tuyển sinh môn Toán khối A năm 1996 — Trường Đại học Đại cương, ĐHQG TP. Hồ Chí Minh"
slug: "05-de-thi-tuyen-sinh-dh-dai-cuong-dhqg-tphcm-1996"
section: "Các kì thi toán"
author: "Nguyễn Văn Minh (Đức Phổ, Quảng Ngãi)"
issue: 240
month: "06"
year: 1997
magazine_pages: "13–14"
pages: "13–14"
lang: vi
permalink: /thtt/240/05-de-thi-tuyen-sinh-dh-dai-cuong-dhqg-tphcm-1996/
---

*(Thời gian làm bài: 180 phút)*

## Đề thi

### A. Phần bắt buộc

**Câu I.**
1. Khảo sát sự biến thiên và vẽ đồ thị $(C)$ của hàm số $y = x^3 - 6x^2 + 9x$.
2. Tìm tất cả các đường thẳng đi qua điểm $A(4; 4)$ và cắt $(C)$ tại ba điểm phân biệt.

**Câu II.** Cho phương trình:
$$\sqrt{x^2 - 2x + m^2} = |x - 1| - m. \tag{1}$$
1. Giải phương trình $(1)$ với $m = 2$.
2. Giải và biện luận phương trình $(1)$ theo $m$.

**Câu III.** Cho hàm số:
$$y_k = \frac{2k\cos x + k + 1}{\cos x + \sin x + 2}.$$
1. Tìm các giá trị nhỏ nhất và lớn nhất của hàm số $y_1$ ứng với $k = 1$.
2. Xác định tham số $k$ sao cho giá trị lớn nhất của hàm số $y_k$ là nhỏ nhất.

**Câu IV.**
1. Tính tích phân $I = \int_1^2 \dfrac{\ln x}{x^2}\,dx$.
2. Đặt $J(t) = \int_1^t \left(\dfrac{\ln x}{x}\right)^2 dx$ với $t > 1$. Tính $J(t)$ theo $t$, từ đó suy ra rằng $J(t) < 2$, $\forall t > 1$.

### B. Phần tự chọn *(Thí sinh chọn một trong hai câu V.A hoặc V.B)*

**Câu V.A.** Cho Parabol $(P): y = x^2 - 2x + 3$ và $(D)$ là đường thẳng cùng phương với đường thẳng $y = 2x$ sao cho $(D)$ cắt $(P)$ tại điểm $A$ và $B$.
1. Viết phương trình của $(D)$ khi hai tiếp tuyến với $(P)$ tại $A$ và $B$ vuông góc với nhau.
2. Viết phương trình của $(D)$ khi độ dài của đoạn $AB = 10$.

**Câu V.B.** Cho tứ diện $ABCD$ có $AB = CD = 2x$ và 4 cạnh còn lại đều có độ dài bằng $1$.
1. Tính diện tích toàn phần (tổng diện tích của 4 mặt) của tứ diện theo $x$.
2. Xác định $x$ để diện tích toàn phần đạt giá trị lớn nhất.

## Đáp án

*(Đáp án này tòa soạn đã sắp xếp và trình bày lại trên cơ sở lời giải của bạn Nguyễn Văn Minh, Khối 4 – Thị trấn Đức Phổ – Quảng Ngãi gửi tới Tòa soạn.)*

### Câu I

1. Tập xác định: $\mathbb{R}$.
   $$y' = 3x^2 - 12x + 9 \implies y' = 0 \iff \left[\begin{array}{l} x = 1 \\ x = 3. \end{array}\right.$$

   Ta có bảng biến thiên:

   | $x$ | $-\infty$ | | $1$ | | $3$ | | $+\infty$ |
   | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
   | $y'$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |
   | $y$ | $-\infty$ | $\nearrow$ | $4$ | $\searrow$ | $0$ | $\nearrow$ | $+\infty$ |

   Hàm số đạt cực đại tại $x = 1$ ($y_{\text{CĐ}} = 4$) và đạt cực tiểu tại $x = 3$ ($y_{\text{CT}} = 0$). Vì $y'' = 6x - 12$ nên đồ thị có điểm uốn $(2; 2)$. Đồ thị tiếp xúc với $Ox$ tại $(3; 0)$ và cắt $Ox$ tại $O(0; 0)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/240/figures/fig-05-do-thi-cau1.svg' | relative_url }}" alt="Đồ thị hàm số y = x^3 - 6x^2 + 9x">
  <figcaption>Đồ thị hàm số $y = x^3 - 6x^2 + 9x$</figcaption>
</figure>

2. Đường thẳng $x = 4$ đi qua $A(4; 4)$ chỉ cắt đồ thị tại 1 điểm chính là $A$ nên không thỏa mãn. Xét các đường thẳng còn lại đi qua $A$ là các đường thẳng có phương trình $y = k(x - 4) + 4$.

   Đường thẳng này cắt $(C)$ tại 3 điểm phân biệt $\iff$ phương trình $x^3 - 6x^2 + 9x = k(x - 4) + 4$ có 3 nghiệm phân biệt $\iff (x - 4)(x^2 - 2x + 1 - k) = 0$ có 3 nghiệm phân biệt $\iff t(x) = x^2 - 2x + 1 - k$ có 2 nghiệm phân biệt khác $4$:
   $$\iff \begin{cases} \Delta' > 0 \\ t(4) \ne 0 \end{cases} \iff \begin{cases} k > 0 \\ 9 - k \ne 0 \end{cases} \iff 0 < k \ne 9.$$

   Các đường thẳng thỏa mãn bài toán có phương trình $y = k(x - 4) + 4$ với $0 < k \ne 9$.

### Câu II

1. Với $m = 2$ thì $(1)$ trở thành $\sqrt{x^2 - 2x + 4} = |x - 1| - 2$. Ta thấy với mọi $x$ thì:
   $$\sqrt{x^2 - 2x + 4} = \sqrt{(x - 1)^2 + 3} > \sqrt{(x - 1)^2} = |x - 1| > |x - 1| - 2$$
   nên phương trình vô nghiệm.

2. Đặt $t = |x - 1| \ge 0$ thì phương trình trở thành:
   $$\sqrt{t^2 + m^2 - 1} = t - m \tag{2}$$
   $$\iff \begin{cases} t \ge m \\ t^2 + m^2 - 1 = (t - m)^2 \end{cases} \iff \begin{cases} t \ge m \\ 2mt = 1. \end{cases} \tag{3}$$

   - Nếu $m = 0$ thì $(3)$ vô nghiệm $\Rightarrow (2)$ vô nghiệm $\Rightarrow (1)$ vô nghiệm.
   - Nếu $m \ne 0$ thì $(3) \iff t = \dfrac{1}{2m}$. Phương trình $(1)$ có nghiệm:
     $$\iff \begin{cases} \dfrac{1}{2m} \ge m \\ \dfrac{1}{2m} \ge 0 \end{cases} \iff 0 < m \le \frac{\sqrt{2}}{2}.$$
     Khi đó $|x - 1| = \dfrac{1}{2m} \iff x = 1 \pm \dfrac{1}{2m} = \dfrac{2m \pm 1}{2m}$.

   *Tóm lại:* Với $m \le 0$ hoặc $m > \dfrac{\sqrt{2}}{2}$ thì $(1)$ vô nghiệm. Với $0 < m \le \dfrac{\sqrt{2}}{2}$ thì $(1)$ có 2 nghiệm $x = \dfrac{2m \pm 1}{2m}$.

### Câu III

Trước hết ta tìm tập giá trị của $y_k$, tức là tìm $y_k$ để phương trình:
$$y_k = \frac{2k\cos x + k + 1}{\cos x + \sin x + 2} \tag{*}$$
có nghiệm đối với ẩn $x$.

Nhận xét: $\cos x + \sin x + 2 = 2 + \sqrt{2}\sin\left(x + \dfrac{\pi}{4}\right) > 0$ với mọi $x$ nên:
$$(*) \iff (y_k - 2k)\cos x + y_k\sin x = k + 1 - 2y_k.$$

Do đó $(*)$ có nghiệm đối với ẩn $x$:
$$\begin{aligned}
&\iff (y_k - 2k)^2 + y_k^2 \ge (k + 1 - 2y_k)^2 \\
&\iff 2y_k^2 - 4y_k - 3k^2 + 2k + 1 \le 0 \\
&\iff 1 - \frac{\sqrt{2}}{2}\sqrt{3k^2 - 2k + 1} \le y_k \le 1 + \frac{\sqrt{2}}{2}\sqrt{3k^2 - 2k + 1}.
\end{aligned}$$

Vậy:
$$y_k \text{ lớn nhất } = 1 + \frac{\sqrt{2}}{2}\sqrt{3k^2 - 2k + 1}, \qquad y_k \text{ nhỏ nhất } = 1 - \frac{\sqrt{2}}{2}\sqrt{3k^2 - 2k + 1}.$$

1. Với $k = 1$ thì $y_1$ lớn nhất $= 2$ và $y_1$ nhỏ nhất $= 0$.
2. Gọi $y_k$ lớn nhất là $F(k)$ thì:
   $$F(k) = 1 + \frac{\sqrt{2}}{2}\sqrt{3\left(k - \frac{1}{3}\right)^2 + \frac{2}{3}} \ge 1 + \frac{\sqrt{3}}{3} \quad \forall k.$$
   Đẳng thức xảy ra $\iff k = \dfrac{1}{3}$, vậy $F(k)$ nhỏ nhất $= 1 + \dfrac{\sqrt{3}}{3}$ khi và chỉ khi $k = \dfrac{1}{3}$.

### Câu IV

1. Đặt $u = \ln x \Rightarrow du = \dfrac{dx}{x}$; $dv = \dfrac{dx}{x^2} \Leftarrow v = -\dfrac{1}{x}$. Do đó:
   $$I = \int_1^2 u\,dv = \left.uv\right|_1^2 - \int_1^2 v\,du = \left.\frac{-\ln x}{x}\right|_1^2 + \int_1^2 x^{-2}\,dx = \frac{-\ln 2}{2} - \left.\frac{1}{x}\right|_1^2 = \frac{1 - \ln 2}{2}.$$

2. Đặt $u = \ln^2 x \Rightarrow du = \dfrac{2\ln x\,dx}{x}$; $dv = \dfrac{dx}{x^2} \Leftarrow v = -\dfrac{1}{x}$. Ta có với $t > 1$ thì:
   $$J(t) = \int_1^t u\,dv = \left.uv\right|_1^t - \int_1^t v\,du = \left.\frac{-\ln^2 x}{x}\right|_1^t + 2\int_1^t \frac{\ln x\,dx}{x^2} = \frac{-\ln^2 t}{t} + 2I(t).$$
   Xét $I(t) = \int_1^t \dfrac{\ln x\,dx}{x^2}$, làm tương tự câu 1, ta có $I(t) = \dfrac{t - 1 - \ln t}{t}$. Suy ra:
   $$J(t) = \frac{-\ln^2 t}{t} + 2\frac{t - 1 - \ln t}{t} = 2 - \frac{\ln^2 t + 2\ln t + 2}{t} = 2 - \frac{(\ln t + 1)^2 + 1}{t} < 2 \quad \text{với } t > 1.$$

### Câu V.A

1. Phương trình của $(D)$ là $y = 2x + k$. $(D)$ cắt $(P)$ tại hai điểm phân biệt $A, B \iff$ phương trình $x^2 - 2x + 3 = 2x + k$ có 2 nghiệm phân biệt $\iff$ phương trình:
   $$x^2 - 4x + 3 - k = 0 \tag{**}$$
   có 2 nghiệm phân biệt $\iff \Delta' > 0 \iff k > -1$.

   Ta có các hoành độ $x_A, x_B$ của $A, B$ là các nghiệm của $(**)$. Theo định lí Vi-ét thì $x_A + x_B = 4$ và $x_A x_B = 3 - k$.

   Xét $y = x^2 - 2x + 3$ có $y' = 2x - 2$, nên các tiếp tuyến của $(P)$ tại $A, B$ có hệ số góc lần lượt là $2x_A - 2$, $2x_B - 2$. Hai tiếp tuyến này vuông góc với nhau:
   $$\begin{aligned}
   &\iff (2x_A - 2)(2x_B - 2) = -1 \\
   &\iff 4x_A x_B - 4(x_A + x_B) + 4 = -1 \\
   &\iff 4(3 - k) - 16 + 4 = -1 \iff -4k = -1 \iff k = \frac{1}{4} > -1.
   \end{aligned}$$
   Khi đó phương trình của $(D)$ là $y = 2x + \dfrac{1}{4}$.

2. $AB = 10 \iff \sqrt{(x_A - x_B)^2 + (y_A - y_B)^2} = 10$. Vì $y_A = 2x_A + k$; $y_B = 2x_B + k$ nên điều kiện trên trở thành:
   $$\begin{aligned}
   \sqrt{5(x_A - x_B)^2} = 10 &\iff \sqrt{5\big[(x_A + x_B)^2 - 4x_A x_B\big]} = 10 \\
   &\iff \sqrt{5[16 - 4(3 - k)]} = 10 \\
   &\iff \sqrt{(4k + 4)5} = 10 \iff (k + 1) \cdot 20 = 100 \iff k + 1 = 5 \iff k = 4 > -1.
   \end{aligned}$$
   Khi đó, phương trình của $(D)$ là $y = 2x + 4$.

### Câu V.B

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/240/figures/fig-05-tu-dien-cau5b.svg' | relative_url }}" alt="Tứ diện ABCD với H là trung điểm CD — Câu V.B">
  <figcaption>Tứ diện $ABCD$ (Câu V.B)</figcaption>
</figure>

1. Gọi $H$ là trung điểm của $DC$ thì $AH \perp CD$.
   $$\implies S_{\triangle ACD} = \frac{1}{2} CD \cdot AH = x\sqrt{1 - x^2}.$$
   Nhưng các mặt của tứ diện là các tam giác bằng nhau nên:
   $$S_{tp} = 4x\sqrt{1 - x^2}.$$

2. Vì $x > 0$ nên $S_{tp} = 4\sqrt{x^2(1 - x^2)}$. Áp dụng bất đẳng thức Cô-si ta có:
   $$\sqrt{x^2(1 - x^2)} \le \frac{x^2 + 1 - x^2}{2} = \frac{1}{2} \implies S_{tp} \le 2 \text{ (đơn vị diện tích)}.$$
   Đẳng thức xảy ra $\iff x^2 = 1 - x^2 = \dfrac{1}{2} \iff x = \dfrac{\sqrt{2}}{2}$ (vì $x > 0$). Giá trị này của $x$ đảm bảo tồn tại tứ diện ($0 < x < 1$).

   Vậy $S_{tp}$ đạt giá trị lớn nhất là $2 \iff x = \dfrac{\sqrt{2}}{2}$.

*NGUYỄN VĂN MINH*
