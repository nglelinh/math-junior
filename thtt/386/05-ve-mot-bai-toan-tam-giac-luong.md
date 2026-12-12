---
layout: thtt_article
title: "Về một bài toán tam giác lượng"
slug: "05-ve-mot-bai-toan-tam-giac-luong"
section: "Nhiều cách giải cho một bài toán"
author: "Phan Cung Đức (GV khối THPT chuyên ĐHKHTN – ĐHQG Hà Nội)"
issue: 386
month: "08"
year: 2009
magazine_pages: "8, 11"
pages: "8, 11"
lang: vi
permalink: /thtt/386/05-ve-mot-bai-toan-tam-giac-luong/
---

Việc tìm nhiều lời giải khác nhau cho một bài toán cũng là một phương pháp tốt để rèn luyện kĩ năng làm bài tập. Chúng ta hãy bắt đầu với bài toán:

> *Cho tam giác $ABC$ với $a, b, c$ là các cạnh tương ứng với các đỉnh $A, B, C$ và $R$ là bán kính đường tròn ngoại tiếp. Chứng minh rằng*
> $$\frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca} \ge \frac{1}{R^2}.$$

Để có nhiều lời giải đối với bài toán này, chúng ta sẽ sử dụng các kết quả quen thuộc sau và việc chứng minh xin dành cho bạn đọc:

Với mọi tam giác $ABC$ ta có các bất đẳng thức:
1. $a^2 + b^2 + c^2 \le 9R^2$.
2. $R \ge 2r$ ($r$ là bán kính đường tròn nội tiếp).
3. $\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} \le \dfrac{1}{8}$.

**Lời giải 1.** Sử dụng bất đẳng thức Cauchy, ta có

$$\frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca} \ge 3\sqrt[3]{\frac{1}{a^2 b^2 c^2}} \ge 3\sqrt[3]{\frac{1}{\left(\frac{a^2 + b^2 + c^2}{3}\right)^3}} = \frac{9}{a^2 + b^2 + c^2}.$$

Sử dụng kết quả 1, ta có đpcm. Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều. $\square$

**Lời giải 2.** Ta luôn có $(ab + bc + ca)\left(\dfrac{1}{ab} + \dfrac{1}{bc} + \dfrac{1}{ca}\right) \ge 9$. Suy ra $\dfrac{1}{ab} + \dfrac{1}{bc} + \dfrac{1}{ca} \ge \dfrac{9}{ab + bc + ca}$.

Mặt khác, theo bất đẳng thức Bunyakovski $(ab + bc + ca)^2 \le (a^2 + b^2 + c^2)(b^2 + c^2 + a^2)$, dẫn đến $ab + bc + ca \le a^2 + b^2 + c^2$. Từ đó, sử dụng kết quả 1 ta có đpcm. $\square$

**Lời giải 3.** Xét $\dfrac{1}{ab} + \dfrac{1}{bc} + \dfrac{1}{ca} = \dfrac{a + b + c}{abc} = \dfrac{1}{2rR}$ (vì $S_{ABC} = \left(\dfrac{a + b + c}{2}\right)r = \dfrac{abc}{4R}$). Từ kết quả 2, ta có đpcm. $\square$

**Lời giải 4.** Vì $h_a = \dfrac{bc}{2R}$, $h_b = \dfrac{ca}{2R}$, $h_c = \dfrac{ab}{2R}$ và $\dfrac{1}{h_a} + \dfrac{1}{h_b} + \dfrac{1}{h_c} = \dfrac{1}{r}$ nên ta có

$$\frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca} = \frac{1}{2R}\left(\frac{1}{h_a} + \frac{1}{h_b} + \frac{1}{h_c}\right) = \frac{1}{2Rr}.$$

Từ đó, sử dụng kết quả 2, ta có đpcm. $\square$

**Lời giải 5.** Ta thấy BĐT $\dfrac{1}{ab} + \dfrac{1}{bc} + \dfrac{1}{ca} \ge \dfrac{1}{R^2} \Leftrightarrow \dfrac{2p}{abc} \ge \dfrac{1}{R^2} = \dfrac{16S^2}{(abc)^2} \Leftrightarrow abc \ge 8(p - a)(p - b)(p - c)$ (theo công thức Heron).

Mặt khác, từ bất đẳng thức Cauchy, ta có $a = (p - b) + (p - c) \ge 2\sqrt{(p - b)(p - c)}$; $b = (p - c) + (p - a) \ge 2\sqrt{(p - c)(p - a)}$; $c = (p - a) + (p - b) \ge 2\sqrt{(p - a)(p - b)}$. Suy ra $abc \ge 8(p - a)(p - b)(p - c) \Rightarrow$ đpcm. $\square$

**Lời giải 6.** *(Tiếp trang 11)* Sử dụng bất đẳng thức $(a + b)^2 \ge 4ab \Leftrightarrow \dfrac{1}{ab} \ge \dfrac{4}{(a + b)^2}$, suy ra

$$\frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca} \ge 4\left(\frac{1}{(a+b)^2} + \frac{1}{(b+c)^2} + \frac{1}{(c+a)^2}\right) \ge 4\cdot\frac{9}{(a+b)^2 + (b+c)^2 + (c+a)^2}$$

$$= \frac{18}{(a^2 + b^2 + c^2) + (ab + bc + ca)} \ge \frac{9}{a^2 + b^2 + c^2}.$$

Sử dụng kết quả 1, ta có đpcm. $\square$

**Lời giải 7.** Sử dụng định lí sin đối với tam giác $ABC$, ta thấy bất đẳng thức

$$\frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca} \ge \frac{1}{R^2} \Leftrightarrow \sin A + \sin B + \sin C \ge 4\sin A\sin B\sin C$$

$$\Leftrightarrow 4\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2} \ge 32\sin\frac{A}{2}\cos\frac{A}{2}\sin\frac{B}{2}\cos\frac{B}{2}\sin\frac{C}{2}\cos\frac{C}{2} \Leftrightarrow \sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} \le \frac{1}{8}.$$

Sử dụng kết quả 3, ta có đpcm. $\square$
