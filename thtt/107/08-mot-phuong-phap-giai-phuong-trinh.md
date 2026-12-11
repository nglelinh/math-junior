---
layout: thtt_article
title: "Một phương pháp giải phương trình"
slug: "08-mot-phuong-phap-giai-phuong-trinh"
section: "Bạn đọc tìm tòi"
author: "Tạ Văn Tự"
issue: 107
month: "3–4"
year: 1979
magazine_pages: "14–16"
lang: vi
permalink: /thtt/107/08-mot-phuong-phap-giai-phuong-trinh/
---

Khi giải phương trình

$$16x^4 - 32x^3 + 8x^2 + 8x + 1 = 0$$

bằng cách chia cho $x^2$ và đặt $y = 4x - 1/x$, ta đưa được nó về một phương trình bậc hai đối với $y$. Phương pháp này có vai trò quan trọng khi giải toán vì nó đưa việc giải phương trình bậc cao về giải phương trình bậc thấp hơn. Tuy nhiên cũng có phương trình không giải được bằng phương pháp đó, ví dụ phương trình

$$x^4 + 2x^3 - 12x^2 - 13x + 42 = 0.$$

Vấn đề được đặt ra là: các phương trình có các hệ số như thế nào thì áp dụng được phương pháp trên? Kết luận sẽ được nêu bằng các mệnh đề sau đây:

### Mệnh đề 1

Cho phương trình bậc $2n$:

$$f(x) = a_0 x^{2n} + a_1 x^{2n-1} + \dots + a_n x^n + \dots + a_{2n-1} x + a_{2n} = 0.$$

Nếu có số $t \ne 0$ sao cho

$$a_{n-j} = a_{n+j} t^j \quad \text{với mọi } j = 1, 2, \dots, n,$$

thì phương trình trên có thể đưa được về một phương trình bậc $n$.

**Chứng minh.** Theo giả thiết: $a_0 = a_{2n} t^n$, nên từ $a_0 \ne 0$ và $t \ne 0$ suy ra $a_{2n} \ne 0$. Như vậy $x = 0$ không phải là nghiệm của phương trình, ta có phương trình tương đương (bằng cách chia cho $x^n$):

$$a_0 x^n + a_1 x^{n-1} + \dots + a_n + \dots + \frac{a_{2n-1}}{x^{n-1}} + \frac{a_{2n}}{x^n} = 0$$

hay

$$\left(a_0 x^n + \frac{a_{2n}}{x^n}\right) + \dots + \left(a_{n-j} x^j + \frac{a_{n+j}}{x^j}\right) + \dots + \left(a_{n-1} x + \frac{a_{n+1}}{x}\right) + a_n = 0.$$

Theo giả thiết $a_{n-j} = a_{n+j} t^j$ ($1 \le j \le n$), nên phương trình trên tương đương với:

$$a_{2n}\left[(tx)^n + \frac{1}{x^n}\right] + \dots + a_{n+j}\left[(tx)^j + \frac{1}{x^j}\right] + \dots + a_{n+1}\left[tx + \frac{1}{x}\right] + a_n = 0$$

hay

$$a_{2n} Y_n + \dots + a_{n+j} Y_j + \dots + a_{n+1} Y_1 + a_n = 0$$

với

$$Y_j = (tx)^j + \frac{1}{x^j} \quad (1 \le j \le n).$$

Theo nhị thức Niu-tơn

$$(a + b)^j = C_j^0 a^j + \dots + C_j^k a^{j-k} b^k + \dots + C_j^j b^j,$$

ta có

$$\left(tx + \frac{1}{x}\right)^j = (tx)^j + t C_j^1 (tx)^{j-2} + t^2 C_j^2 (tx)^{j-4} + \dots + t^k C_j^k (tx)^{j-2k} + \dots + t^k C_j^{j-k} \frac{1}{x^{j-2k}} + \dots + \frac{1}{x^j}$$

với $k$ là số tự nhiên và $0 \le k \le j$. Từ đó ta có

$$Y_j = (tx)^j + \frac{1}{x^j} = \left(tx + \frac{1}{x}\right)^j - \left[t C_j^1 (tx)^{j-2} + C_j^{j-1} \frac{t}{x^{j-2}}\right] - \dots - \left[t^k C_j^k (tx)^{j-2k} + t^k C_j^{j-k} \frac{1}{x^{j-2k}}\right] - \dots$$

hay

$$Y_j = Y_1^j - t C_j^1 Y_{j-2} - \dots - t^k C_j^k Y_{j-2k} - \dots \tag{1}$$

Từ (1) với $j = 3$ và $j = 2$ ta có:

$$\begin{aligned}
Y_3 &= Y_1^3 - t C_3^1 Y_1, \tag{2} \\
Y_2 &= Y_1^2 - t C_2^1. \tag{3}
\end{aligned}$$

Từ (1), (2), (3) bằng cách truy hồi ta có thể biểu diễn được mọi $Y_j$ qua $Y_1$ với số mũ cao nhất của $Y_1$ là $n$. Vậy phương trình đưa được về dạng $F(Y_1) = 0$ với số mũ cao nhất của $Y_1$ là $n$. Đó là điều cần chứng minh.

**Ví dụ 1.** Giải phương trình

$$16x^8 - 8x^7 - 56x^6 + 16x^5 + 52x^4 - 8x^3 - 14x^2 + x + 1 = 0.$$

Ta thấy với $t = -2 = a_3/a_5$, $a_2/a_6 = (-2)^2$, $a_1/a_7 = (-2)^3$, $a_0/a_8 = (-2)^4$, thỏa mãn giả thiết của mệnh đề 1. Vậy có thể đưa phương trình về một phương trình bậc bốn.

Ta có phương trình tương đương:

$$\left(16x^4 + \frac{1}{x^4}\right) + \left(-8x^3 + \frac{1}{x^3}\right) - 14\left(4x^2 + \frac{1}{x^2}\right) - 8\left(-2x + \frac{1}{x}\right) + 52 = 0.$$

Do

$$\begin{aligned}
16x^4 + \frac{1}{x^4} &= \left(\frac{1}{x} - 2x\right)^4 + 8\left(\frac{1}{x} - 2x\right)^2 + 8, \\
-8x^3 + \frac{1}{x^3} &= \left(\frac{1}{x} - 2x\right)^3 + 6\left(\frac{1}{x} - 2x\right), \\
4x^2 + \frac{1}{x^2} &= \left(\frac{1}{x} - 2x\right)^2 + 4,
\end{aligned}$$

nên phương trình trên tương đương với

$$\left(\frac{1}{x} - 2x\right)^4 + \left(\frac{1}{x} - 2x\right)^3 - 6\left(\frac{1}{x} - 2x\right)^2 - 2\left(\frac{1}{x} - 2x\right) + 4 = 0.$$

Đặt $Y = \dfrac{1}{x} - 2x$ thì có:

$$Y^4 + Y^3 - 6Y^2 - 2Y + 4 = 0.$$

Ta lại có $t = -1/2$ thỏa mãn giả thiết của mệnh đề 1. Vậy ta có phương trình tương đương

$$\left(Y^2 + \frac{4}{Y^2}\right) + \left(Y - \frac{2}{Y}\right) - 6 = 0,$$

đưa được về

$$Z^2 + Z - 2 = 0 \quad \text{với } Z = Y - \frac{2}{Y}.$$

Phương trình có nghiệm $Z = 1$ và $Z = -2$.

Từ $Z$ tìm ra $Y$ và cuối cùng tìm ra $8$ nghiệm của phương trình là:

$$\begin{aligned}
x_1 &= 1, \quad x_2 = -\frac{1}{2}, \quad x_{3,4} = \frac{-1 \pm \sqrt{3}}{2}, \\
x_{5,6} &= \frac{1 - \sqrt{3} \pm \sqrt{12 - 2\sqrt{3}}}{4}, \\
x_{7,8} &= \frac{1 + \sqrt{3} \pm \sqrt{12 + 2\sqrt{3}}}{4}.
\end{aligned}$$

**Ví dụ 2.** Giải phương trình

$$96x^4 + 24\sqrt{3}\,x^3 - 5x^2 + 6x + 2 = 0.$$

Ta thấy $t = 4\sqrt{3}$ thỏa mãn giả thiết của mệnh đề 1, nên đưa được về việc giải phương trình bậc hai.

### Mệnh đề 2

Để hoàn thiện phương pháp, các bạn tự chứng minh mệnh đề sau đây:

*Phương trình bậc $2n$*

$$f(x) = a_0 x^{2n} + a_1 x^{2n-1} + \dots + a_{2n} = 0$$

*muốn đưa được về một phương trình bậc $n$ bằng cách chia cho $x^n$ thì điều kiện cần và đủ là có số $t \ne 0$ sao cho*

$$a_{n-j} = a_{n+j} t^j \quad \text{với mọi } j = 1, 2, \dots, n.$$

### Một số chú ý

1. Cần chú ý dấu của các hệ số: $a_{n-2k}$ và $a_{n+2k}$ phải cùng dấu thì mới sử dụng được phương pháp nói trên.
2. Nếu có thể thì dùng phép thế dạng $y = x^m$ sau đó mới dùng phương pháp trên. Ví dụ phương trình

$$16x^{12} - 32x^9 + 8x^6 + 8x^3 + 1 = 0$$

nên đưa về

$$16y^4 - 32y^3 + 8y^2 + 8y + 1 = 0$$

rồi mới áp dụng phương pháp.

### Bài tập áp dụng

Cuối cùng xin đưa ra vài phương trình để các bạn áp dụng phương pháp trên:

1. $x^4 + 2x^3 - 2x^2 + 10x + 25 = 0$.
2. $5\sqrt{3}\,x^4 + x^3 - 10\sqrt{7}\,x^2 - 2x + 4\sqrt{75} = 0$.
3. $5x^{12} + 4x^9 - 18x^6 - 12x^3 + 45 = 0$.
4. $8x^6 - 16x^5 + 2x^4 + 12x^3 + 3x^2 - 36x + 27 = 0$.
5. $2x^8 + 9x^7 + 20x^6 + 33x^5 + 48x^4 + 66x^3 + 80x^2 + 72x + 32 = 0$.
