---
layout: thtt_article
title: "Phương pháp tách trong biến đổi phân thức đại số"
slug: "02-phuong-phap-tach-trong-bien-doi-phan-thuc-dai-so"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Đức Trường (GV THCS Đa Tốn, Gia Lâm, Hà Nội)"
issue: 282
month: "12"
year: 2000
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/282/02-phuong-phap-tach-trong-bien-doi-phan-thuc-dai-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/282/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Bài viết này được hình thành từ bài tập rút gọn ở SGK lớp 8:

*Chứng minh rằng biểu thức sau không phụ thuộc vào biến:*
$$\frac{1}{(x - y)(y - z)} + \frac{1}{(z - x)(x - y)} + \frac{1}{(y - z)(z - x)}$$
*với $x \ne y$, $y \ne z$, $z \ne x$.*

Việc biến đổi cho thấy biểu thức trên bằng $0$. Từ kết quả trên ta có thể suy ra hằng đẳng thức $(*)$:
$$\frac{1}{(x - y)(x - z)} = \frac{1}{(z - y)(x - z)} + \frac{1}{(x - y)(y - z)}$$
trong đó $x, y, z$ đôi một khác nhau.

*Ghi nhớ:* Từ vế trái, ta lần lượt thay $x - y$ bởi $z - y$, thay $x - z$ bởi $y - z$ và giữ nguyên thừa số kia sẽ có $2$ số hạng ở vế phải.

Khi gặp bài biến đổi phân thức đại số, nếu biết vận dụng hằng đẳng thức $(*)$ nhiều khi dẫn đến kết quả nhanh hơn.

**Bài 1.** Cho $a \ne b$; $b \ne c$; $c \ne a$. Chứng minh biểu thức sau không phụ thuộc vào $a, b, c$:
$$A = \frac{a^2}{(a - b)(a - c)} + \frac{b^2}{(b - c)(b - a)} + \frac{c^2}{(c - a)(c - b)}.$$

*Lời giải.* Vận dụng hằng đẳng thức $(*)$ trong đó thay tử số $1$ bởi $b^2$ ta có:
$$\begin{aligned}
A &= \frac{a^2}{(a - b)(a - c)} + \frac{b^2}{(a - c)(b - a)} + \frac{b^2}{(b - c)(c - a)} + \frac{c^2}{(c - a)(c - b)} \\
&= \frac{(a - b)(a + b)}{(a - b)(a - c)} + \frac{(c - b)(c + b)}{(c - a)(c - b)} = \frac{a + b}{a - c} + \frac{c + b}{c - a} \\
&= \frac{a + b}{a - c} - \frac{c + b}{a - c} = \frac{a - c}{a - c} = 1.
\end{aligned}$$

**Bài 2.** Cho $a \ne b$, $b \ne c$; $c \ne a$. Rút gọn biểu thức:
$$B = \frac{(x - b)(x - c)}{(a - b)(a - c)} + \frac{(x - c)(x - a)}{(b - c)(b - a)} + \frac{(x - a)(x - b)}{(c - a)(c - b)}.$$

*Lời giải.* Vận dụng $(*)$ ta có:
$$\begin{aligned}
B &= \frac{(x - b)(x - c)}{(a - b)(a - c)} + \frac{(x - c)(x - a)}{(a - c)(b - a)} + \frac{(x - c)(x - a)}{(b - c)(c - a)} + \frac{(x - a)(x - b)}{(c - a)(c - b)} \\
&= \frac{x - c}{(a - b)(a - c)}[(x - b) - (x - a)] + \frac{x - a}{(c - a)(c - b)}[(x - b) - (x - c)] \\
&= \frac{(x - c)(a - b)}{(a - b)(a - c)} + \frac{(x - a)(c - b)}{(c - b)(c - a)} = \frac{x - c}{a - c} + \frac{x - a}{c - a} = \frac{x - c}{a - c} - \frac{x - a}{a - c} = \frac{a - c}{a - c} = 1.
\end{aligned}$$

**Bài 3.** Cho các số $a, b, c, x$ đôi một khác nhau. Chứng minh rằng:
$$\frac{a}{(a - b)(a - c)(x - a)} + \frac{b}{(b - a)(b - c)(x - b)} + \frac{c}{(c - a)(c - b)(x - c)} = \frac{x}{(x - a)(x - b)(x - c)}.$$

*Lời giải.* Vận dụng hằng đẳng thức $(*)$ trong đó thay tử số $1$ bởi $\dfrac{b}{x - b}$ ta có:
$$\begin{aligned}
\text{VT} &= \frac{a}{(a - b)(a - c)(x - a)} + \frac{b}{(c - a)(b - c)(x - b)} + \frac{b}{(b - a)(a - c)(x - b)} + \frac{c}{(c - a)(c - b)(x - c)} \\
&= \frac{1}{(a - b)(a - c)}\left[\frac{a}{x - a} - \frac{b}{x - b}\right] + \frac{1}{(c - a)(c - b)}\left[\frac{c}{x - c} - \frac{b}{x - b}\right] \\
&= \frac{1}{(a - b)(a - c)} \cdot \frac{ax - bx}{(x - a)(x - b)} + \frac{1}{(c - a)(c - b)} \cdot \frac{cx - bx}{(x - c)(x - b)} \\
&= \frac{x}{(a - c)(x - a)(x - b)} + \frac{x}{(c - a)(x - c)(x - b)} \\
&= \frac{x}{(a - c)(x - b)}\left[\frac{1}{x - a} - \frac{1}{x - c}\right] = \frac{x}{(a - c)(x - b)} \cdot \frac{a - c}{(x - a)(x - c)} \\
&= \frac{x}{(x - a)(x - b)(x - c)} \quad \text{(đpcm)}.
\end{aligned}$$

Qua ba bài trên, ta thấy có thể sử dụng phương pháp tách cho nhiều bài toán mà các biến có vai trò bình đẳng. Sau đây là một số bài tập trong đó các biến có vai trò bình đẳng song để sử dụng phương pháp tách cần dựa vào đặc trưng của từng bài.

**Bài 4.** Cho $a, b, c$ đôi một khác nhau, chứng minh:
$$\frac{b - c}{(a - b)(a - c)} + \frac{c - a}{(b - c)(b - a)} + \frac{a - b}{(c - a)(c - b)} = \frac{2}{a - b} + \frac{2}{b - c} + \frac{2}{c - a}.$$

*Lời giải.* Dễ thấy:
$$\frac{b - c}{(a - b)(a - c)} = \frac{b - a}{(a - b)(a - c)} + \frac{a - c}{(a - b)(a - c)} = \frac{1}{c - a} + \frac{1}{a - b} \qquad (1)$$
Tương tự, ta có:
$$\frac{c - a}{(b - c)(b - a)} = \frac{1}{a - b} + \frac{1}{b - c} \qquad (2)$$
$$\frac{a - b}{(c - a)(c - b)} = \frac{1}{b - c} + \frac{1}{c - a} \qquad (3)$$
Cộng (1), (2), (3) ta có điều phải chứng minh.

**Bài 5.** Rút gọn biểu thức:
$$\frac{a^2 - bc}{(a + c)(a + b)} + \frac{b^2 - ac}{(b + c)(b + a)} + \frac{c^2 - ab}{(c + a)(c + b)}$$
với điều kiện $a \ne -b$, $b \ne -c$, $c \ne -a$.

*Lời giải.* Ta có:
$$\frac{a^2 - bc}{(a + b)(a + c)} = \frac{a^2 + ab - bc - ab}{(a + b)(a + c)} = \frac{a(a + b)}{(a + b)(a + c)} - \frac{b(c + a)}{(a + b)(a + c)} = \frac{a}{a + c} - \frac{b}{a + b} \qquad (1)$$
Tương tự:
$$\frac{b^2 - ac}{(b + a)(b + c)} = \frac{b}{b + a} - \frac{c}{b + c} \qquad (2)$$
$$\frac{c^2 - ab}{(c + a)(c + b)} = \frac{c}{c + b} - \frac{a}{c + a} \qquad (3)$$
Cộng (1), (2), (3) ta được kết quả là $0$.

**Bài 6.** Cho ba phân thức $\dfrac{a - b}{1 + ab}$; $\dfrac{b - c}{1 + bc}$; $\dfrac{c - a}{1 + ac}$. Chứng minh rằng tổng ba phân thức bằng tích của chúng.

*Hướng dẫn giải:* Thay $\dfrac{b - c}{1 + bc} = \dfrac{b - a}{1 + bc} + \dfrac{a - c}{1 + bc}$ rồi lấy thừa số chung là các tử thức.

## Bài tập tự luyện

Sau đây là một số bài tập có thể giải bằng phương pháp tách:

**Bài 1.** Cho $T_k = \dfrac{a^k(a + b)(a + c)}{(a - b)(a - c)} + \dfrac{b^k(b + c)(b + a)}{(b - c)(b - a)} + \dfrac{c^k(c + a)(c + b)}{(c - a)(c - b)}$. Tính $T_0; T_1; T_2$.

**Bài 2.** Chứng minh:
- a) $\dfrac{a(x - b)(x - c)}{(a - b)(a - c)} + \dfrac{b(x - c)(x - a)}{(b - c)(b - a)} + \dfrac{c(x - a)(x - b)}{(c - a)(c - b)} = x$.
- b) $\dfrac{a^2(x - b)(x - c)}{(a - b)(a - c)} + \dfrac{b^2(x - c)(x - a)}{(b - c)(b - a)} + \dfrac{c^2(x - a)(x - b)}{(c - a)(c - b)} = x^2$.
- c) $\dfrac{(b + c)(x - b)(x - c)}{(a - b)(a - c)} + \dfrac{(a + c)(x - c)(x - a)}{(b - c)(b - a)} + \dfrac{(a + b)(x - a)(x - b)}{(c - a)(c - b)} = a + b + c - x$.

**Bài 3.** Rút gọn biểu thức:
$$R = \frac{a - b}{a + b} + \frac{b - c}{b + c} + \frac{c - a}{c + a} + \frac{(a - b)(b - c)(c - a)}{(a + b)(b + c)(c + a)}.$$

**Bài 4.** Cho:
$$Q_n = \frac{a^n}{(a - b)(a - c)(a - d)} + \frac{b^n}{(b - c)(b - d)(b - a)} + \frac{c^n}{(c - d)(c - a)(c - b)} + \frac{d^n}{(d - a)(d - b)(d - c)}.$$
Tính $Q_0; Q_1; Q_2; Q_3$.

**Bài 5.** Chứng minh đẳng thức:
$$\frac{b^2 - c^2}{(a + b)(a + c)} + \frac{c^2 - a^2}{(b + c)(b + a)} + \frac{a^2 - b^2}{(c + a)(c + b)} = \frac{b - c}{b + c} + \frac{c - a}{c + a} + \frac{a - b}{a + b}.$$

> **Nhắn tin:** Các bạn được giải trong các kì thi trên Tạp chí *Toán học và Tuổi trẻ* năm 2000 hãy gửi địa chỉ mới nhất để Tòa soạn tiện liên hệ. — *THTT*
