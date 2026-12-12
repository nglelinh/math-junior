---
layout: thtt_article
title: "Bất đẳng thức \"nhỏ\" và công hiệu \"to\""
slug: "08-bat-dang-thuc-nho-va-cong-hieu-to"
section: "Bạn đọc tìm tòi"
author: "Vũ Quang Minh (THPT chuyên Nguyễn Trãi, Hải Dương)"
issue: 440
month: "02"
year: 2014
magazine_pages: "15–16"
pages: "15–16"
lang: vi
permalink: /thtt/440/08-bat-dang-thuc-nho-va-cong-hieu-to/
---

Bài viết này giới thiệu một ứng dụng mạnh của một bất đẳng thức (BĐT) quen thuộc với tư tưởng chủ đạo là *phương pháp cân bằng hệ số*.

**Bất đẳng thức cơ sở.** *Với hai số $x, y$ không âm ta có*

$$x^3 + y^3 \ge y^2 x + x^2 y. \tag{*}$$

**Lời giải.** Ta luôn có $(x - y)^2(x + y) \ge 0 \Leftrightarrow (x^2 - 2xy + y^2)(x + y) \ge 0 \Leftrightarrow x^3 + y^3 \ge x^2 y + xy^2$. Đẳng thức ở $(*)$ xảy ra khi $x = y$. $\blacksquare$

Ta sẽ dùng BĐT $(*)$ để giải quyết một số bài toán sau.

**Bài toán 1.** *Cho các số dương $a, b, c$. Chứng minh rằng*

$$\frac{a^3}{a^2 + b^2 + ab} + \frac{b^3}{b^2 + c^2 + bc} + \frac{c^3}{c^2 + a^2 + ca} \ge \frac{a + b + c}{3}. \tag{1}$$

**Lời giải.** Trước hết chứng minh BĐT phụ

$$\frac{a^3}{a^2 + b^2 + ab} \ge \frac{2a - b}{3}. \tag{2}$$

Thật vậy, do $a^2 + b^2 + ab > 0$ nên (2) $\Leftrightarrow 3a^3 \ge (2a - b)(a^2 + b^2 + ab) \Leftrightarrow a^3 + b^3 \ge a^2 b + ab^2$ (luôn đúng bởi $(*)$).

Tương tự ta có $\dfrac{b^3}{b^2 + c^2 + bc} \ge \dfrac{2b - c}{3}$ và $\dfrac{c^3}{c^2 + a^2 + ca} \ge \dfrac{2c - a}{3}$.

Cộng theo vế ba BĐT trên ta được $\text{VT (1)} \ge \dfrac{(2a - b) + (2b - c) + (2c - a)}{3} = \dfrac{a + b + c}{3}$ (đpcm). $\blacksquare$

**Nhận xét.** Vì sao ta tìm được BĐT phụ (2)? Xét dạng $\dfrac{a^3}{a^2 + b^2 + ab} \ge xa + yb \Leftrightarrow (1 - x)a^3 + (-y)b^3 \ge (x + y)(a^2 b + ab^2)$. Quan sát BĐT $(*)$ ta chọn $x, y$ sao cho $1 - x = -y = x + y \Leftrightarrow x = \dfrac{2}{3};\; y = -\dfrac{1}{3}$.

**Bài toán 2.** *Cho các số dương $a, b, c$. Chứng minh rằng*

$$\frac{19b^3 - a^3}{ab + 5b^2} + \frac{19c^3 - b^3}{bc + 5c^2} + \frac{19a^3 - c^3}{ca + 5a^2} \le 3(a + b + c).$$

**Nhận xét.** Ta chọn $x, y$ sao cho $\dfrac{19b^3 - a^3}{ab + 5b^2} \le xa + yb \Leftrightarrow (19 - 5y)b^3 - a^3 \le xa^2 b + (5x + y)ab^2$. Cân bằng hệ số theo $(*)$: $19 - 5y = -1 = x = 5x + y \Leftrightarrow x = -1;\; y = 4$.

**Lời giải.** Trước hết chứng minh BĐT phụ $\dfrac{19b^3 - a^3}{ab + 5b^2} \le 4b - a$ (biến đổi tương đương dẫn đến BĐT $(*)$). Tương tự cho hai phân thức còn lại rồi cộng theo vế ta được đpcm. Đẳng thức xảy ra khi $a = b = c$. $\blacksquare$

**Bài toán 3.** *Cho ba số dương $a, b, c$. Chứng minh rằng*

$$\frac{3a^3 + 7b^3}{2a + 3b} + \frac{3b^3 + 7c^3}{2b + 3c} + \frac{3c^3 + 7a^3}{2c + 3a} \ge 3(a^2 + b^2 + c^2) - (ab + bc + ca).$$

**Nhận xét.** Chọn $x, y$ sao cho $\dfrac{3a^3 + 7b^3}{2a + 3b} \ge xa^2 + yb^2 - ab \Leftrightarrow (3 - 2x)a^3 + (7 - 3y)b^3 \ge (2y - 3)ab^2 + (3x - 2)a^2 b$. Cân bằng theo $(*)$: $3 - 2x = 7 - 3y = 2y - 3 = 3x - 2 \Leftrightarrow x = 1;\; y = 2$.

Dễ dàng kiểm tra $\dfrac{3a^3 + 7b^3}{2a + 3b} \ge a^2 + 2b^2 - ab$. Cộng ba BĐT tương tự ta có đpcm. $\blacksquare$

**Bài toán 4.** *Cho các số dương $a, b, c$. Chứng minh rằng*

$$\frac{4a^3 + 5b^3 - 3a^2 b + 10ab^2}{3a + b} + \frac{4b^3 + 5c^3 - 3b^2 c + 10bc^2}{3b + c} + \frac{4c^3 + 5a^3 - 3c^2 a + 10ca^2}{3c + a} \ge 5(a^2 + b^2 + c^2) - (ab + bc + ca).$$

**Nhận xét.** Chọn $x, y$ sao cho $\dfrac{4a^3 + 5b^3 - 3a^2 b + 10ab^2}{3a + b} \ge xa^2 + yb^2 - ab$ và cân bằng hệ số theo $(*)$, ta tìm được $x = 1;\; y = 4$, từ đó giải quyết bài toán nhanh gọn.

## Bài tập

Cho các số dương $a, b, c$. Chứng minh rằng:

1) $\dfrac{5b^3 - a^3}{ab + 3b^2} + \dfrac{5c^3 - b^3}{bc + 3c^2} + \dfrac{5a^3 - c^3}{ca + 3a^2} \le a + b + c$;

2) $\dfrac{41a^3 - b^3}{ab + 7a^2} + \dfrac{41b^3 - c^3}{bc + 7b^2} + \dfrac{41c^3 - a^3}{ca + 7c^2} \le 5(a + b + c)$;

3) $\dfrac{29a^3 - b^3}{6a^2 + ab} + \dfrac{29b^3 - c^3}{6b^2 + bc} + \dfrac{29c^3 - a^3}{6c^2 + ca} \le 4(a + b + c)$.
