---
layout: thtt_article
title: "Sử dụng vai trò như nhau của các biến để chứng minh bất đẳng thức"
slug: "03-su-dung-vai-tro-nhu-nhau-cua-cac-bien-de-chung-minh-bat-dang-thuc"
section: "Dành cho Trung học cơ sở"
author: "Cao Văn Dũng (GV THPT Quang Trung, Đống Đa, Hà Nội)"
issue: 397
month: "07"
year: 2010
magazine_pages: "2–3, 9"
pages: "2–3, 9"
lang: vi
permalink: /thtt/397/03-su-dung-vai-tro-nhu-nhau-cua-cac-bien-de-chung-minh-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/397/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Chứng minh bất đẳng thức (BĐT) là dạng toán khó, thường gặp trong các kì thi vào lớp 10 THPT chuyên. Khi các biến tham gia có vai trò như nhau, ta có thể sắp xếp thứ tự của chúng để đơn giản hóa bài toán. Dưới đây là một số thí dụ minh họa.

### Thí dụ 1 (BĐT Schur)
*Cho các số thực $a, b, c$ không âm. Chứng minh rằng*

$$a(a-b)(a-c) + b(b-c)(b-a) + c(c-a)(c-b) \ge 0.$$

**Lời giải.** Do vai trò của $a, b, c$ là như nhau nên có thể giả sử $a \ge b \ge c$.

- Nếu có hai trong ba số $a, b, c$ bằng nhau thì BĐT hiển nhiên đúng.
- Nếu $a > b > c$, chia hai vế BĐT cần chứng minh cho $(a-b)(b-c)(a-c) > 0$ ta được BĐT tương đương:

$$\frac{a}{b-c} - \frac{b}{a-c} + \frac{c}{a-b} \ge 0.$$

BĐT trên luôn đúng vì

$$\begin{cases} a > b > 0 \\ 0 < b-c < a-c \end{cases} \Rightarrow \frac{a}{b-c} > \frac{b}{a-c} \quad \text{và} \quad \frac{c}{a-b} > 0. \qquad \square$$

### Thí dụ 2
*Cho các số thực $a, b, c$ đôi một khác nhau thuộc đoạn $[0; 2]$. Chứng minh rằng*

$$\frac{1}{(a-b)^2} + \frac{1}{(b-c)^2} + \frac{1}{(c-a)^2} \ge \frac{9}{4}.$$

**Lời giải.** Sử dụng BĐT Cauchy với $x > 0, y > 0$ ta có

$$\left(\frac{1}{x^2} + \frac{1}{y^2}\right)(x+y)^2 \ge 2\frac{1}{xy}\cdot 4xy = 8 \implies \frac{1}{x^2} + \frac{1}{y^2} \ge \frac{8}{(x+y)^2}. \tag{1}$$

Đẳng thức xảy ra khi và chỉ khi $x = y$.

Do vai trò của $a, b, c$ là như nhau nên có thể giả sử $a > b > c$. Áp dụng BĐT (1) cho cặp số dương $a - b$ và $b - c$, ta có

$$\frac{1}{(a-b)^2} + \frac{1}{(b-c)^2} \ge \frac{8}{(a-b+b-c)^2} = \frac{8}{(a-c)^2}.$$

Đẳng thức xảy ra khi và chỉ khi $a - b = b - c$. Suy ra

$$\frac{1}{(a-b)^2} + \frac{1}{(b-c)^2} + \frac{1}{(c-a)^2} \ge \frac{8}{(a-c)^2} + \frac{1}{(c-a)^2} = \frac{9}{(a-c)^2}.$$

Mặt khác, do $a, c \in [0; 2]$ và $a > c$ nên $0 < a - c \le 2$ (đẳng thức khi $a = 2, c = 0$). Do đó

$$\frac{1}{(a-b)^2} + \frac{1}{(b-c)^2} + \frac{1}{(c-a)^2} \ge \frac{9}{(a-c)^2} \ge \frac{9}{4}.$$

Đẳng thức xảy ra khi $(a; b; c) = (2; 1; 0)$ và các hoán vị. $\square$

### Thí dụ 3
*Cho ba số dương $a, b, c$ thoả mãn $a + b + c + abc = 4$. Chứng minh rằng*

$$a + b + c \ge ab + bc + ca.$$

**Lời giải.** Do vai trò của $a, b, c$ là như nhau nên giả sử $a \ge b \ge c$. Từ giả thiết ta có

$$3c + c^3 \le 4 = a + b + c + abc \le 3a + a^3 \implies a \ge 1 \text{ và } c \le 1.$$

- **Trường hợp 1:** $a \ge b \ge 1 \ge c$. Ta có $4 \ge a + b \ge 2\sqrt{ab}$, suy ra $ab \le 4$. Do đó

$$(a+b-2)^2 \ge 4(a-1)(b-1) \ge ab(a-1)(b-1)$$

$$\Leftrightarrow (a+b-ab)(ab+1) \ge (4-a-b)(a+b-1) \Leftrightarrow a+b-ab \ge \frac{4-a-b}{ab+1}(a+b-1). \tag{1}$$

Mặt khác, từ giả thiết suy ra $c = \dfrac{4-a-b}{ab+1}$. Kết hợp với (1) ta có

$$a + b - ab \ge c(a+b-1) \Leftrightarrow a + b + c \ge ab + bc + ca \quad \text{(đpcm)}.$$

- **Trường hợp 2:** $a \ge 1 \ge b \ge c$. Ta có $(a-1)(b-1)(c-1) \ge 0 \Rightarrow a + b + c \ge ab + bc + ca + 1 - abc$ (2).

Mặt khác, theo BĐT Cauchy cho các số dương: $4 = a + b + c + abc \ge 4\sqrt[4]{abc\cdot abc} \Rightarrow abc \le 1$. Kết hợp với (2) ta có điều phải chứng minh. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. $\square$

### Thí dụ 4
*Cho ba số thực dương $a, b, c$ thoả mãn $abc = 1$. Chứng minh rằng*

$$\frac{1}{\sqrt{1+a^2}} + \frac{1}{\sqrt{1+b^2}} + \frac{1}{\sqrt{1+c^2}} \le \frac{3}{\sqrt{2}}.$$

**Lời giải.** Giả sử $a \ge b \ge c$. Do $abc = 1$ nên $bc \le 1$ và $a \ge 1$. Ta có

$$\left(\frac{1}{\sqrt{1+b^2}} + \frac{1}{\sqrt{1+c^2}}\right)^2 \le 2\left(\frac{1}{1+b^2} + \frac{1}{1+c^2}\right) = 2\left(1 + \frac{1 - b^2c^2}{(1+b^2)(1+c^2)}\right)$$

$$\le 2\left(1 + \frac{1-b^2c^2}{(1+bc)^2}\right) = \frac{4}{1+bc} = \frac{4a}{1+a}.$$

Suy ra

$$\frac{1}{\sqrt{1+b^2}} + \frac{1}{\sqrt{1+c^2}} \le 2\sqrt{\frac{a}{1+a}}. \tag{1}$$

Mặt khác, ta có

$$\frac{1}{\sqrt{1+a^2}} \le \frac{\sqrt{2}}{1+a}. \tag{2}$$

Ta sẽ chứng minh

$$2\sqrt{\frac{a}{1+a}} + \frac{\sqrt{2}}{1+a} \le \frac{3}{\sqrt{2}}. \tag{3}$$

Thật vậy, BĐT (3) tương đương với

$$1 + 3a - 2\sqrt{2a(1+a)} \ge 0 \Leftrightarrow \left(\sqrt{2a} - \sqrt{1+a}\right)^2 \ge 0 \quad \text{(luôn đúng)}.$$

Từ (1), (2) và (3) suy ra điều phải chứng minh. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. $\square$

### Thí dụ 5
*Cho các số thực dương $a, b, c$ thoả mãn $a + b + c = 3$. Chứng minh rằng*

$$a^2 + b^2 + c^2 + abc \ge 4.$$

**Lời giải.** Giả sử $a \ge b \ge c$, suy ra $c \le 1$. Ta có

$$a^2 + b^2 + c^2 + abc = 9 - 2(ab + bc + ca) + abc = 9 + ab(c-2) - 2c(3-c).$$

Lại có $ab \le \left(\dfrac{a+b}{2}\right)^2 = \left(\dfrac{3-c}{2}\right)^2$ và $c - 2 < 0$ nên

$$a^2 + b^2 + c^2 + abc \ge 9 + (c-2)\left(\frac{3-c}{2}\right)^2 - 2c(3-c). \tag{1}$$

Ta sẽ chứng minh

$$9 + (c-2)\left(\frac{3-c}{2}\right)^2 - 2c(3-c) \ge 4. \tag{2}$$

Thật vậy, $(2) \Leftrightarrow (c-1)^2(c+2) \ge 0$ (luôn đúng). Từ (1) và (2) suy ra điều phải chứng minh. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. $\square$

### Thí dụ 6
*Cho $a, b, c$ là các số thực không âm thoả mãn $a^2 + b^2 + c^2 = 3$. Chứng minh rằng*

$$ab^2 + bc^2 + ca^2 \le 2 + abc.$$

**Lời giải.** *(Tiếp trang 9)* Do vai trò của $a, b, c$ là hoán vị vòng quanh nên có thể giả sử $a = \max\{a, b, c\}$. Xét hai khả năng:

- **Với $a \ge b \ge c \ge 0$:** Ta có $a(b-a)(b-c) \le 0 \Leftrightarrow a^2b + abc \ge ab^2 + ca^2 \Leftrightarrow ab^2 + bc^2 + ca^2 \le a^2b + bc^2 + abc$ (1).

Mà $a^2b + bc^2 - 2 = b(3 - b^2) - 2 = -(b-1)^2(b+2) \le 0$ (2). Từ (1) và (2) suy ra điều phải chứng minh.

- **Với $a \ge c \ge b \ge 0$:** Ta có $b(c-a)(c-b) \le 0 \Leftrightarrow ab^2 + bc^2 + ca^2 \le ca^2 + cb^2 + abc$ (3).

Lại có $ca^2 + cb^2 - 2 = c(3 - c^2) - 2 = -(c-1)^2(c+2) \le 0$ (4). Từ (3) và (4) suy ra điều phải chứng minh.

Đẳng thức xảy ra khi và chỉ khi $(a; b; c) = (1; 1; 1), (\sqrt{2}; 0; 1), (0; 1; \sqrt{2}), (1; \sqrt{2}; 0)$. $\square$

### Bài tập luyện tập

1. Cho $a, b, c$ là các số thực không âm thoả mãn $a + b + c = 1$. Chứng minh rằng
$$ab + bc + ca - 3abc \ge \frac{1}{4}.$$
2. Giả sử $a, b, c$ là các số thực không âm thoả mãn $a^2 + b^2 + c^2 + abc = 4$. Chứng minh rằng
$$abc + 2 \ge ab + bc + ca \ge abc.$$
3. Cho ba số thực $a, b, c$ thuộc đoạn $[-1; 1]$. Chứng minh rằng
$$|(a-b)(b-c)| + |(b-c)(c-a)| + |(c-a)(a-b)| \ge \frac{5}{2}|(a-b)(b-c)(c-a)|.$$
4. Chứng minh rằng với ba số thực $a, b, c$ bất kì thuộc đoạn $[1; 2]$ ta có bất đẳng thức
$$(a+b+c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \le 10.$$
5. Cho các số thực $a, b, c$ thuộc đoạn $[0; 1]$. Chứng minh rằng
$$a(1-b) + b(1-c) + c(1-a) \le 1.$$
