---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/136 – Bài 10/136)"
slug: "04-giai-bai-ky-truoc-136"
section: "Giải bài kỳ trước"
issue: 139
month: "9–10"
year: 1984
magazine_pages: "7–12"
lang: vi
permalink: /thtt/139/04-giai-bai-ky-truoc-136/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/139/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
</figure>

## Bài 1/136

*Cho dãy số $\{x_n\}$ như sau: $x_1 = 20$, $x_2 = 100$ và*

$$x_{n+1} = 4x_n + 5x_{n-1} - 1964, \qquad \forall n \ge 2.$$

*Chứng minh rằng, tồn tại một số của dãy chia hết cho $1984$.*

**Lời giải:** Đặt $x_n = 1984\alpha_n + r_n$, $\forall n \ge 1$, trong đó $\alpha_n$ và $r_n$ là các số nguyên và $0 \le r_n < 1984$.

Xét dãy cặp số $(r_1, r_2);\ (r_2, r_3);\ \dots;\ (r_n, r_{n+1});\ \dots$

Vì dãy này vô hạn mà số các số $r_i$ hữu hạn nên phải tồn tại hai số tự nhiên $l, m$ (giả sử $m > l$) sao cho $(r_l, r_{l+1}) = (r_m, r_{m+1})$ theo nghĩa

$$\begin{cases} r_l = r_m \\ r_{l+1} = r_{m+1} \end{cases} \tag{I}$$

Ta sẽ chứng tỏ rằng, khi đó $r_{l-1} = r_{m-1}$.

Thật vậy, xét hiệu:

$$\begin{aligned}
5x_{m-1} - 5x_{l-1} &= (x_{m+1} - 4x_m + 1964) - (x_{l+1} - 4x_l + 1964) \\
&= (x_{m+1} - x_{l+1}) - 4(x_m - x_l) \\
&= [1984(\alpha_{m+1} - \alpha_{l+1}) + (r_{m+1} - r_{l+1})] - 4[1984(\alpha_m - \alpha_l) + (r_m - r_l)] \\
&= 1984[(\alpha_{m+1} - \alpha_{l+1}) - 4(\alpha_m - \alpha_l)] \qquad (\text{theo (I)}).
\end{aligned}$$

Suy ra $5(x_{m-1} - x_{l-1}) \mathrel{\vdots} 1984$ và do $(5, 1984) = 1$ nên $(x_{m-1} - x_{l-1}) \mathrel{\vdots} 1984$. Từ đây ta có $r_{m-1} = r_{l-1}$.

Tương tự ta cũng có $r_{l-2} = r_{m-2}$ và cứ tiếp tục quá trình trên ta nhận được:

$$\begin{cases} r_2 = r_{2 + (m - l)} \\ r_1 = r_{1 + (m - l)} \end{cases} \tag{II}$$

Ta sẽ chứng tỏ rằng $x_{m-l} \mathrel{\vdots} 1984$. Thật vậy, ta có:

$$\begin{aligned}
5x_{m-l} &= x_{m-l+2} - 4x_{m-l+1} + 1964 \\
&= 1984\alpha_{m-l+2} + r_{m-l+2} - 4(1984\alpha_{m-l+1} + r_{m-l+1}) + 1964 \\
&= 1984(\alpha_{m-l+2} - 4\alpha_{m-l+1}) + (r_2 - 4r_1) + 1964 \qquad (\text{theo (II)}).
\end{aligned}$$

Từ điều kiện đầu bài ta có $r_1 = 20$, $r_2 = 100$ và do vậy:

$$5x_{m-l} = 1984(\alpha_{m-l+2} - 4\alpha_{m-l+1}) + 1984.$$

Suy ra $5x_{m-l} \mathrel{\vdots} 1984$ và do $(5, 1984) = 1$ nên $x_{m-l} \mathrel{\vdots} 1984$ (đ.p.c.m.).

*Nhận xét:* Các bạn Đỗ Duy Khánh (Nha Trang), Lê Thanh Hà (Thanh Hóa), Lê Bá Tường (Long Xuyên), Trần Hưng (Hà Bắc), Nguyễn Ngọc Văn Khoa và Lâm Tùng Giang (Đà Nẵng) có lời giải tốt. — *Nguyễn Khắc Minh*

## Bài 2/136

*Với mỗi số tự nhiên $A = \overline{a_1a_2\dots a_n}$ ($a_1 \ne 0$) ta ký hiệu $\vec{A}$ là số $\overline{a_n a_{n-1}\dots a_1}$. Hãy tìm tất cả các số tự nhiên $k$ có tính chất sau: Nếu số tự nhiên $A$ là bội của $k$ thì số tự nhiên $\vec{A}$ cũng là bội của $k$.*

**Lời giải:** Dễ thấy $1, 3, 9, 11, 33, 99$ là các số tự nhiên có tính chất nêu trên. Đó là những ước số của $99$. Ta sẽ chứng minh mọi số $k$ có tính chất nêu trên là ước số của $99$.

Giả sử $k$ là số có $m$ chữ số do đó $k < 10^m$. Trong $10^m - 1$ số tự nhiên liên tiếp từ $10^m + 1$ đến $2 \cdot 10^m - 1$ có ít nhất một số chia hết cho $k$. Số đó là $\overline{1a_1a_2\dots a_m}$. Khi đó số $\overline{a_m\dots a_2 a_1 1}$ cũng chia hết cho $k$. Vậy $k$ và $10$ nguyên tố cùng nhau.

Cũng vậy, trong $10^m - 1$ số tự nhiên liên tiếp từ $5 \cdot 10^{m+1} + 1$ đến $51 \cdot 10^m - 1$ có một số chia hết cho $k$. Giả sử đó là số $B$ viết dưới dạng cơ số $10$ là $\overline{50b_1b_2\dots b_m}$. Khi đó cả $\vec{B}$ và do đó $M = \vec{B}\cdot 10^{m+1} + B$ cũng chia hết cho $k$. Ta có

$$M = \overline{b_m\dots b_2 b_1 100 b_1 b_2\dots b_m} \Rightarrow M - \vec{M} = 99 \cdot 10^m.$$

Khi đó $M - \vec{M}$ chia hết cho $k$ hay $99 \cdot 10^m$ chia hết cho $k$. Mà $k$ và $10$ nguyên tố cùng nhau, vậy $k$ phải là ước của $99$.

*Nhận xét:* Bài này không bạn nào có lời giải đầy đủ. — *Quốc Toản*

## Bài 3/136

*Cho dãy số $u_0 = u_1 = 1$, $u_{n+1} = (u_n^2 + 1)/u_{n-1}$ với mọi $n \in \mathbb{N}^*$. Chứng minh $u_n$ nguyên với mọi $n$.*

**Lời giải:** Ta chứng minh bài toán bằng quy nạp. Với $n = 2$ ta có $u_2 = (u_1^2 + 1)/u_0 = (1 + 1)/1 = 2 \Rightarrow u_2$ nguyên.

Giả sử đã chứng minh được $u_n$ nguyên với mọi $n \le k$. Ta có

$$u_{n+1} = \frac{u_n^2 + 1}{u_{n-1}} \Rightarrow u_{n+1} u_{n-1} = u_n^2 + 1.$$

Nên

$$\begin{aligned}
u_{k+1} u_{k-1} &= u_k^2 + 1, \\
u_k u_{k-2} &= u_{k-1}^2 + 1.
\end{aligned}$$

Suy ra

$$\begin{aligned}
u_{k+1} u_{k-1} - u_k u_{k-2} &= u_k^2 - u_{k-1}^2 \\
\Rightarrow u_{k-1}(u_{k+1} + u_{k-1}) &= u_k(u_k + u_{k-2}) \\
\Rightarrow \frac{u_k}{u_{k+1} + u_{k-1}} &= \frac{u_{k-1}}{u_k + u_{k-2}}.
\end{aligned}$$

Tương tự

$$\frac{u_{k-1}}{u_k + u_{k-2}} = \frac{u_{k-2}}{u_{k-1} + u_{k-3}} = \dots = \frac{u_1}{u_2 + u_0} = \frac{1}{2 + 1} = \frac{1}{3}.$$

Do đó

$$\frac{u_k}{u_{k+1} + u_{k-1}} = \frac{1}{3} \Rightarrow u_{k+1} = 3u_k - u_{k-1} \Rightarrow u_{k+1} \text{ nguyên (vì } u_k, u_{k-1} \text{ nguyên).}$$

Vậy $u_n$ nguyên với mọi $n$.

*Nhận xét:* Các bạn Lê Thanh Hà (Thanh Hóa), Lâm Tùng Giang và Nguyễn Ngọc Văn Khoa (Đà Nẵng), Trần Hưng (Hà Bắc), Nguyễn Quang Thái (ĐHSP Hà Nội 1) có lời giải tốt. — *Đ.B.K.*

## Bài 4/136

*Cho $0 < a, b, c \le 1$. Chứng minh:*

$$\frac{a}{b + c + 1} + \frac{b}{c + a + 1} + \frac{c}{a + b + 1} + (1 - a)(1 - b)(1 - c) \le 1.$$

**Lời giải** *(của bạn Nguyễn Hồ Anh Nguyên, lớp 11 CT Phan Châu Trinh, Đà Nẵng)*:

Trước hết ta chứng minh, nếu $0 \le \alpha, \beta \le 1$ thì:

$$(1 - \alpha)(1 - \beta) \le \frac{1}{1 + \alpha + \beta}. \tag{*}$$

Thật vậy, áp dụng bất đẳng thức Cô-si cho $3$ số không âm $(1 - \alpha)$, $(1 - \beta)$, $(1 + \alpha + \beta)$ ta có:

$$\left(\frac{1 - \alpha + 1 - \beta + 1 + \alpha + \beta}{3}\right)^3 \ge (1 - \alpha)(1 - \beta)(1 + \alpha + \beta) \Leftrightarrow (1 - \alpha)(1 - \beta) \le \frac{1}{1 + \alpha + \beta}.$$

Để ý rằng $\frac{a}{a + b + c} + \frac{b}{a + b + c} + \frac{c}{a + b + c} = 1$. Khi đó bất đẳng thức của đề ra có thể viết thành:

$$\frac{a}{b + c + 1} + \frac{b}{a + c + 1} + \frac{c}{a + b + 1} + (1 - a)(1 - b)(1 - c) \le \frac{a}{a + b + c} + \frac{b}{a + b + c} + \frac{c}{a + b + c}$$

$$\Leftrightarrow S = \frac{a(1 - a)}{(a + b + c)(b + c + 1)} + \frac{b(1 - b)}{(a + b + c)(a + c + 1)} + \frac{c(1 - c)}{(a + b + c)(a + b + 1)} \ge (1 - a)(1 - b)(1 - c). \tag{**}$$

Theo $(*)$ ta có:

$$\frac{1}{1 + b + c} \ge (1 - b)(1 - c); \qquad \frac{1}{1 + a + c} \ge (1 - a)(1 - c); \qquad \frac{1}{1 + a + b} \ge (1 - a)(1 - b).$$

Từ đó suy ra:

$$\frac{a(1 - a)}{(a + b + c)(1 + b + c)} \ge \frac{a(1 - a)(1 - b)(1 - c)}{a + b + c}, \tag{1}$$

$$\frac{b(1 - b)}{(a + b + c)(1 + a + c)} \ge \frac{b(1 - a)(1 - b)(1 - c)}{a + b + c}, \tag{2}$$

$$\frac{c(1 - c)}{(a + b + c)(1 + a + b)} \ge \frac{c(1 - a)(1 - b)(1 - c)}{a + b + c}. \tag{3}$$

Cộng vế với vế ba bất đẳng thức $(1)$, $(2)$, $(3)$ ta được bất đẳng thức $(**)$. Và như vậy bất đẳng thức của đề ra được chứng minh.

*Chú ý:*
1. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.
2. Bằng phương pháp của lời giải trên có thể chứng minh được bất đẳng thức tổng quát hơn: Với $0 < a_i \le 1$ ($i = \overline{1, n}$) và $S = \sum_{i=1}^n a_i$ thì:

$$\sum_{i=1}^n \frac{a_i}{1 + S - a_i} + \prod_{i=1}^n (1 - a_i) \le 1.$$

*Nhận xét:* Các bạn Lâm Tùng Giang (Đà Nẵng), Lê Bá Tường (Long Xuyên), Nguyễn Ngọc Văn Khoa (Đà Nẵng)... có lời giải tốt. — *Nguyễn Khắc Minh*

## Bài 5/136

*Tam giác $ABC$ có độ lớn hai góc $\widehat{B}$ và $\widehat{C}$ khác nhau. $AH, AM, AP$ tương ứng là đường cao, trung tuyến, phân giác dựng từ $A$. Chứng minh rằng $PH = PM$ khi và chỉ khi $\sin B \sin C = \sin^2(A/2)$.*

**Lời giải** *(của Nguyễn Ngọc Văn Khoa, lớp 10 CT Phan Châu Trinh, Đà Nẵng)*:

Phân giác $AP$ kéo dài cắt đường tròn ngoại tiếp tại $P'$; $P'$ là điểm giữa cung $BC$ và do đó $P'M \perp BC$ suy ra $AH \parallel P'M$ và $P$ ở trong đoạn $HM$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/139/figures/fig-01-bai-5-136.svg' | relative_url }}" alt="Tam giác ABC nội tiếp đường tròn với đường cao AH, phân giác AP kéo dài cắt đường tròn tại P', trung tuyến AM và P'M vuông góc BC">
  <figcaption>Hình vẽ lời giải Bài 5/136</figcaption>
</figure>

Áp dụng định lý hàm số sin cho hai tam giác $ABP$ và $ACP$ ta được:

$$\frac{BP}{AP} = \frac{\sin(A/2)}{\sin B} \qquad \text{và} \qquad \frac{CP}{AP} = \frac{\sin(A/2)}{\sin C}.$$

Do đó $\sin^2(A/2) = \sin B \sin C$ tương đương với $BP \cdot CP = AP^2$. Do $BP \cdot PC = AP \cdot PP'$ cho nên:

$$\begin{aligned}
\sin^2(A/2) = \sin B \sin C &\Leftrightarrow AP \cdot PP' = AP^2 \\
&\Leftrightarrow PP' = AP \\
&\Leftrightarrow HP = PM \qquad (\text{vì } \widehat{B} \ne \widehat{C}).
\end{aligned}$$

*Nhận xét:* Trong số trước đề ra có sự nhầm lẫn $PH = PM$ thành $MH = MP$. Tất cả các bài gửi về đều đã chỉnh lý và giải tốt; bài của em Nguyễn Ngọc Văn Khoa ngắn gọn, sáng sủa nhất. — *Quốc Toản*

## Bài 6/136

*Tìm tất cả các đa thức $P(x)$ với hệ số nguyên, có bậc không quá $4$, với tính chất: tồn tại $5$ số nguyên khác nhau $x_1, x_2, x_3, x_4, x_5$ sao cho*

$$P(x_1) P(x_2) P(x_3) P(x_4) P(x_5) = -3.$$

**Lời giải:** Vì vai trò của các số $x_1, x_2, x_3, x_4, x_5$ như nhau nên ta có thể giả thiết $|P(x_1)| > |P(x_j)|$ ($j = 2, 3, 4, 5$). Có hai khả năng $P(x_1) = 3$ và $P(x_1) = -3$.

**A)** $P(x_1) = 3$. Khi đó $P(x_2) P(x_3) P(x_4) P(x_5) = -1$. Cần phân biệt hai trường hợp nhỏ:

*A1)* $P(x_2) = P(x_3) = P(x_4) = -1$; $P(x_5) = 1$. Khi đó

$$P(x) = Q(x)(x - x_2)(x - x_3)(x - x_4) - 1 \tag{1}$$

với $Q(x)$ là một đa thức với hệ số nguyên (có bậc không quá $1$).

Thay $x = x_1$ và $x = x_5$ vào $(1)$ ta được

$$Q(x_1)(x_1 - x_2)(x_1 - x_3)(x_1 - x_4) = 4, \tag{2}$$

$$Q(x_5)(x_5 - x_2)(x_5 - x_3)(x_5 - x_4) = 2. \tag{3}$$

Vì vai trò của $x_2, x_3, x_4$ như nhau nên ta có thể coi $x_4 > x_3 > x_2$. Thế thì theo $(2)$: $x_1 - x_2 > x_1 - x_3 > x_1 - x_4$ là những ước giảm dần của $4$.

Theo $(3)$: $x_5 - x_2 > x_5 - x_3 > x_5 - x_4$ là những ước giảm dần của $2$. Nếu $x_1 > x_5$ thì $x_1 - x_2$, $x_1 - x_3$, $x_1 - x_4$, $x_5 - x_4$ là các ước giảm dần của $4$. Suy ra $x_1 - x_2 = 2$; $x_1 - x_3 = 1$; $x_1 - x_4 = -1$; $x_5 - x_4 = -2$. Từ đó suy ra $x_5 - x_4 = -2$ hay $x_3 = x_5$, mâu thuẫn.

Tương tự, nếu $x_1 < x_5$ thì $x_5 - x_2$, $x_5 - x_3$, $x_5 - x_4$, $x_1 - x_4$ là các ước giảm dần của $2$. Điều này không thể xảy ra.

*A2)* $P(x_2) = -1$; $P(x_3) = P(x_4) = P(x_5) = 1$. Khi đó $P(x) = Q(x)(x - x_3)(x - x_4)(x - x_5) + 1$ với $Q(x)$ là một đa thức với hệ số nguyên. Cho $x = x_1$ và $x = x_2$, suy ra:

$$\begin{aligned}
Q(x_1)(x_1 - x_3)(x_1 - x_4)(x_1 - x_5) &= 2, \\
Q(x_2)(x_2 - x_3)(x_2 - x_4)(x_2 - x_5) &= -2.
\end{aligned}$$

Có thể coi rằng $x_5 > x_4 > x_3$ thì $x_1 - x_3, x_1 - x_4, x_1 - x_5$ và $x_5 - x_2, x_4 - x_2, x_3 - x_2$ là các ước giảm dần của $2$.

Nếu $x_1 > x_2$ thì $x_1 - x_3$, $x_1 - x_4$, $x_1 - x_5$, $x_2 - x_5$ là $4$ ước giảm dần của $2$, điều này không xảy ra. Nếu $x_1 < x_2$ thì $x_5 - x_1$, $x_5 - x_2$, $x_4 - x_2$, $x_3 - x_2$ là $4$ ước giảm dần của $2$, điều này cũng không thể xảy ra.

**B)** $P(x_1) = -3$. Khi đó $P(x_2) P(x_3) P(x_4) P(x_5) = 1$. Ta phân biệt $3$ trường hợp nhỏ:

*B1)* $P(x_2) = P(x_3) = P(x_4) = P(x_5) = -1$. Khi đó

$$P(x) = A(x - x_2)(x - x_3)(x - x_4)(x - x_5) - 1 \tag{4}$$

(với $A$ là $1$ số nguyên). Thay $x = x_1$ vào $(4)$ ta được $x_1 - x_2$, $x_1 - x_3$, $x_1 - x_4$, $x_1 - x_5$ là $4$ ước khác nhau của $2$, điều này không thể xảy ra.

*B2)* $P(x_2) = P(x_3) = -1$; $P(x_4) = P(x_5) = 1$. Có thể giả thiết $x_3 > x_2$; $x_5 > x_4$. Khi đó

$$P(x) = Q(x)(x - x_2)(x - x_3) - 1. \tag{5}$$

Thay $x = x_1$, $x = x_4$, $x = x_5$ vào $(5)$ ta được:

$$\begin{aligned}
Q(x_1)(x_1 - x_2)(x_1 - x_3) &= -2, \\
Q(x_4)(x_4 - x_2)(x_4 - x_3) &= 2, \\
Q(x_5)(x_5 - x_2)(x_5 - x_3) &= 2.
\end{aligned}$$

Vậy $x_5 - x_2 > x_4 - x_2 > x_4 - x_3$ là các ước giảm dần của $2$. Suy ra:
- a) Hoặc $x_5 - x_2 = 2$; $x_4 - x_2 = 1$; $x_4 - x_3 = -1$, suy ra $x_5 = x_3$, vô lý.
- b) Hoặc $x_5 - x_2 = 1$; $x_4 - x_2 = -1$; $x_4 - x_3 = -2$, suy ra $x_5 = x_3$, vô lý.

*B3)* $P(x_2) = P(x_3) = P(x_4) = P(x_5) = 1$. Khi đó

$$P(x) = A(x - x_2)(x - x_3)(x - x_4)(x - x_5) + 1 \tag{6}$$

(với $A$ là $1$ số nguyên). Thay $x = x_1$ vào $(6)$ ta được $x_1 - x_2$, $x_1 - x_3$, $x_1 - x_4$, $x_1 - x_5$ là các ước khác nhau của $4$. Có thể coi $x_2 > x_3 > x_4 > x_5$. Các ước của $4$ là $-4, -2, -1, 1, 2, 4$. Suy ra $x_1 - x_2, x_1 - x_3, x_1 - x_4, x_1 - x_5$ là các ước tăng dần của $4$. Nhận xét rằng $x_1 - x_2 \ne \pm 4, \pm 1, 2$ vì khi đó không thể chọn được $4$ ước khác nhau (có tích là ước của $4$). Suy ra:

$$x_1 - x_2 = -2; \quad x_1 - x_3 = -1; \quad x_1 - x_4 = 1; \quad x_1 - x_5 = 2,$$

từ đó $A = -1$. Vậy

$$P(x) = -(x - x_1 - 2)(x - x_1 - 1)(x - x_1 + 1)(x - x_1 + 2) + 1$$

hay

$$P(x) = -(x - x_1)^4 + 5(x - x_1)^2 - 3, \quad \text{với } x_1 \text{ là một số nguyên tùy ý.}$$

*Nhận xét:* Các bạn Lê Bá Tường (Long Xuyên), Trần Hưng (Hà Bắc) có lời giải tốt. — *N.V.M.*

## Bài 7/136

*Hãy tìm giá trị nhỏ nhất của hàm số:*

$$y = \frac{x^6 - 10x^5 + 19x^4 + 62x^3 - 151x^2 - 96x + 257}{x^3 - 5x^2 - 3x + 16}$$

*trên đoạn $[-\sqrt{3};\ \sqrt{3}]$.*

**Lời giải:** Ta có

$$A = x^3 - 5x^2 - 3x + 15 = x^2(x - 5) - 3(x - 5) = (x^2 - 3)(x - 5) = (x - \sqrt{3})(x + \sqrt{3})(x - 5). \tag{1}$$

Mặt khác, hàm số trên có thể biểu diễn được dưới dạng:

$$y = x^3 - 5x^2 - 3x + 16 + \frac{1}{x^3 - 5x^2 - 3x + 16}. \tag{2}$$

Từ $(1)$ ta thấy $A \ge 0$ với $|x| \le \sqrt{3}$, mà $x^3 - 5x^2 - 3x + 16 = A + 1 \ge 1 > 0$, nên từ $(2)$ áp dụng bất đẳng thức Cô-si ta có $y \ge 2$ và dấu bằng đạt được khi và chỉ khi:

$$\begin{aligned}
x^3 - 5x^2 - 3x + 16 = \frac{1}{x^3 - 5x^2 - 3x + 16} &\Leftrightarrow (x^3 - 5x^2 - 3x + 16)^2 = 1 \\
&\Leftrightarrow x^3 - 5x^2 - 3x + 16 = 1 \quad (\text{với } |x| \le \sqrt{3}) \\
&\Leftrightarrow x^3 - 5x^2 - 3x + 15 = 0.
\end{aligned}$$

Theo $(1)$ thì trên đoạn $[-\sqrt{3};\ \sqrt{3}]$ ta có hai nghiệm là $x = \pm\sqrt{3}$.

Tóm lại giá trị nhỏ nhất cần tìm $y_{\min} = 2$ và đạt được tại $x = \sqrt{3}$ hoặc $x = -\sqrt{3}$.

*Nhận xét:* Các bạn Hà Anh Vũ (ĐHSP Hà Nội), Lâm Tùng Giang (Đà Nẵng), Lê Thiện Thanh, Lý Văn Thành (Nghĩa Bình) và Nguyễn Thục Vân (Hà Nội) có lời giải tốt. — *T.V.T.*

## Bài 8/136

*Gọi $V$ là tập hợp tất cả các tam thức bậc hai $P(x) = ax^2 + bx + c$ sao cho $|P(x)| \le 1$ với mọi giá trị $0 \le x \le 1$. Hãy tìm cực đại của $|P'(x)|$ với mọi $P$ nằm trong $V$.*

**Lời giải:** Vì $P'(x) = 2ax + b$ là một hàm bậc nhất nên trên đoạn $[0, 1]$, $P'(x)$ nhận các giá trị cực đại và cực tiểu tại $2$ đầu mút $0$ và $1$, do đó cực đại của $|P'(x)|$ chỉ có thể ở $1$ trong $2$ điểm $x = 0$ hay $x = 1$.

Ta có $P'(1) = 2a + b = 3(a + b + c) - (a + 2b + 4c) + c$, suy ra:

$$\begin{aligned}
|P'(1)| &= |2a + b| \le 3|a + b + c| + |a + 2b + 4c| + |c| \\
&= 3|P(1)| + 4\left|P\left(\frac{1}{2}\right)\right| + |P(0)| \le 3 \cdot 1 + 4 \cdot 1 + 1 = 8, \qquad \forall P \in V.
\end{aligned}$$

Mặt khác $P'(0) = b = (a + 2b + 4c) - (a + b + c) - 3c$, suy ra:

$$\begin{aligned}
|P'(0)| &= |b| \le |a + 2b + 4c| + |a + b + c| + 3|c| \\
&= 4\left|P\left(\frac{1}{2}\right)\right| + |P(1)| + 3|P(0)| \le 8, \qquad \forall P \in V.
\end{aligned}$$

Ta suy ra $|P'(x)| \le 8$ với mọi $x \in [0, 1]$ và mọi $P \in V$.

Cuối cùng ta thấy tam thức $P(x) = 8x^2 - 8x + 1 \in V$ và có $P'(1) = 8$ (và $|P'(0)| = 8$). Vậy cực đại cần tìm là $8$.

*Nhận xét:* Các bạn Lê Thanh Hà và Trịnh Văn Hiện (Thanh Hóa), Trần Hưng (Hà Bắc) có lời giải tốt. — *Đ.B.K.*

## Bài 9/136

*Cho một nửa mặt cầu tâm $O$ bán kính $R$ cố định và hai hình cầu nhỏ thay đổi nhưng luôn tiếp xúc nhau và nội tiếp trong nửa mặt cầu trên. Chứng minh rằng tiếp điểm của hai hình cầu nhỏ luôn luôn nằm trên một mặt cầu cố định.*

**Lời giải:** Gọi $A_1, A_2$ là tiếp điểm của các mặt cầu nhỏ $(O_1)$, $(O_2)$ với hình tròn lớn của nửa hình cầu đã cho; $B_1, B_2$ là các tiếp điểm của các mặt cầu $(O_1)$, $(O_2)$ với nửa mặt cầu đã cho. $CD$ là đường kính của hình cầu tâm $O$ bán kính $R$, vuông góc với mặt phẳng của hình tròn lớn đã cho.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/139/figures/fig-02-bai-9-136.svg' | relative_url }}" alt="Nửa mặt cầu tâm O bán kính R với hai mặt cầu nhỏ (O1), (O2) tiếp xúc nhau tại T và tiếp xúc đường kính CD">
  <figcaption>Hình vẽ lời giải Bài 9/136</figcaption>
</figure>

Ta có $O_i A_i \parallel OC$; $O, O_i, B_i$ thẳng hàng và do $O_i B_i / O_i A_i = OB_i / OC$ nên cũng có $A_i, B_i, C$ thẳng hàng (với $i = 1, 2$). Lại có tứ giác $A_i O D B_i$ nội tiếp vì $\widehat{DB_i C} = \widehat{A_i OD} = 1\text{v}$, nên:

$$CA_i \cdot CB_i = CO \cdot CD = 2R^2 \qquad (i = 1, 2).$$

Do đó $C$ có cùng phương tích với hai mặt cầu $(O_1)$ và $(O_2)$, hay $C$ nằm trên mặt phẳng đẳng phương của hai mặt cầu đó. Từ đó, gọi $T$ là tiếp điểm của hai mặt cầu nhỏ thì ta có $CT$ sẽ là tiếp tuyến chung của chúng và

$$CT^2 = CA_i \cdot CB_i = 2R^2.$$

Vậy $T$ thuộc mặt cầu tâm $C$ bán kính $R\sqrt{2}$ cố định (đ.p.c.m.).

*Nhận xét:* Bạn Lê Thanh Hà (Thanh Hóa) giải đúng và có lời giải gần giống ở trên; các bạn Lê Bá Cường (Long Xuyên), Nguyễn Phú Quý (Đà Nẵng) dùng kiến thức hình học không gian và giải tích cũng có lời giải tương đối tốt. — *T.V.T.*

## Bài 10/136

*Cho tam giác $ABC$ có các cạnh $a, b, c$. Chứng minh rằng ta luôn có bất đẳng thức:*

$$\left(\frac{a^2 + b^2 + c^2}{\cot A + \cot B + \cot C}\right)^3 \le \frac{a^2 b^2 c^2}{\tan(A/2)\tan(B/2)\tan(C/2)}.$$

**Cách 1** *(dựa theo cách giải của các bạn Trần Duy Hinh — Quy Nhơn, Lê Thanh Hà — Thanh Hóa và một số bạn khác)*:

Ta có:

$$a^2 = b^2 + c^2 - 2bc\cos A = b^2 + c^2 - (2bc\sin A)\cot A = b^2 + c^2 - 4S\cot A \qquad (S \text{ là diện tích } \triangle ABC).$$

Từ đó suy ra

$$a^2 + b^2 + c^2 = 4S(\cot A + \cot B + \cot C). \tag{1}$$

Mặt khác,

$$\begin{aligned}
a^2 = b^2 + c^2 - 2bc\cos A &\ge 2bc - 2bc\cos A = 2bc(1 - \cos A) \\
&= 4bc\sin^2(A/2) = 4bc\sin A \cdot \frac{\sin^2(A/2)}{\sin A} = 4S\tan(A/2).
\end{aligned}$$

Do vậy $\frac{a^2}{\tan(A/2)} \ge 4S$. Từ đó suy ra:

$$\frac{a^2 b^2 c^2}{\tan(A/2)\tan(B/2)\tan(C/2)} \ge (4S)^3. \tag{2}$$

Kết hợp $(1)$ và $(2)$ ta được đ.p.c.m. Dấu $=$ xảy ra khi và chỉ khi $a = b = c$, tức $\triangle ABC$ là tam giác đều.

**Cách 2** *(dựa theo cách giải của Lê Bá Tường — Long Xuyên, Trần Hưng — Hà Bắc, Hồ Anh Nguyên — Đà Nẵng và một số bạn khác)*:

Gọi $r$ là bán kính đường tròn nội tiếp $\triangle ABC$. Ta có:

$$r = \frac{S}{p} = (p - a)\tan(A/2) = (p - b)\tan(B/2) = (p - c)\tan(C/2), \tag{1}$$

$$\cot A = \frac{(b^2 + c^2 - a^2)/(2bc)}{2S/(bc)} = \frac{b^2 + c^2 - a^2}{4S}. \tag{2}$$

Từ $(1)$ và $(2)$ ta suy ra bất đẳng thức cần phải chứng minh tương đương với:

$$(4S)^3 \le a^2 b^2 c^2 \cdot \frac{p^3(p - a)(p - b)(p - c)}{S^3} = \frac{p^2 a^2 b^2 c^2}{S}$$

$$\Leftrightarrow (a + b - c)^2 (b + c - a)^2 (c + a - b)^2 \le a^2 b^2 c^2. \tag{3}$$

Mà

$$\begin{cases}
a^2 \ge a^2 - (b - c)^2 = (a + b - c)(a + c - b), \\
b^2 \ge b^2 - (a - c)^2 = (a + b - c)(b + c - a), \\
c^2 \ge c^2 - (a - b)^2 = (a + c - b)(b + c - a).
\end{cases}$$

Nhân các vế tương ứng ta được $(3)$.

*Nhận xét:* Một số bạn khác còn dùng hệ thức Ơ-le để chứng minh. — *N.V.M.*
