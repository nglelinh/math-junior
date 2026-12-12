---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 9)"
issue: 488
section: "Nhiều cách giải cho một bài toán"
author: "Trương Quang An – Lê Mai"
pages: "44–45"
permalink: /thtt/488/12-nhieu-cach-giai-cho-mot-bai-toan/
lang: vi
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/488/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

**Bài toán 9.** Cho $a, b, c$ là các số thực dương. Chứng minh rằng:
$$S = \frac{a}{b} + \frac{b}{c} + \frac{c}{a} + \frac{a+b+c}{\sqrt{a^2+b^2+c^2}} \ge 3 + \sqrt{3}.$$

### Cách giải 1

Theo BĐT Schwarz, ta có:
$$\frac{a}{b} + \frac{b}{c} + \frac{c}{a} = \frac{a^2}{ab} + \frac{b^2}{bc} + \frac{c^2}{ca} \ge \frac{(a+b+c)^2}{ab+bc+ca} = 2 + \frac{a^2+b^2+c^2}{ab+bc+ca}.$$
Khi đó:
$$S \ge 2 + \frac{a^2+b^2+c^2}{ab+bc+ca}\left(1 - \frac{\sqrt{3}}{2}\right) + \frac{\sqrt{3}}{2}\cdot\frac{a^2+b^2+c^2}{ab+bc+ca} + \frac{a+b+c}{2\sqrt{a^2+b^2+c^2}} + \frac{a+b+c}{2\sqrt{a^2+b^2+c^2}}.$$
Sử dụng bất đẳng thức Cauchy ta có:
$$\frac{\sqrt{3}}{2}\cdot\frac{a^2+b^2+c^2}{ab+bc+ca} + \frac{a+b+c}{2\sqrt{a^2+b^2+c^2}} + \frac{a+b+c}{2\sqrt{a^2+b^2+c^2}} \ge 3\sqrt[3]{\frac{\sqrt{3}(a+b+c)^2}{8(ab+bc+ca)}} \ge 3\sqrt[3]{\frac{\sqrt{3}\cdot 3(ab+bc+ca)}{8(ab+bc+ca)}} = \frac{3\sqrt{3}}{2}.$$
Kết hợp với $\dfrac{a^2+b^2+c^2}{ab+bc+ca} \ge 1$, suy ra:
$$S \ge 2 + \left(1 - \frac{\sqrt{3}}{2}\right) + \frac{3\sqrt{3}}{2} = 3 + \sqrt{3}.$$
Đẳng thức xảy ra khi và chỉ khi $a = b = c$.

### Cách giải 2

*Nhận xét.* Với $a, b, c$ là các số thực dương thì $a+b+c \le \sqrt{3(a^2+b^2+c^2)} \Leftrightarrow (a-b)^2 + (b-c)^2 + (c-a)^2 \ge 0$.

Theo bất đẳng thức Cauchy ta có:
$$\frac{ab^2}{c} + ac + \frac{bc^2}{a} + ba + \frac{ca^2}{b} + bc \ge 2(ab+bc+ca) \Rightarrow \frac{ab^2}{c} + \frac{bc^2}{a} + \frac{ca^2}{b} \ge ab+bc+ca.$$
Từ đó:
$$(ab+bc+ca)\left(\frac{a}{b}+\frac{b}{c}+\frac{c}{a}\right) = (a^2+b^2+c^2) + (ab+bc+ca) + \frac{ab^2}{c} + \frac{bc^2}{a} + \frac{ca^2}{b} \ge (a+b+c)^2.$$
Suy ra $\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a} \ge \dfrac{(a+b+c)^2}{ab+bc+ca}$. Từ đây ta có đánh giá:
$$\begin{aligned}
S &\ge \frac{(a+b+c)^2}{ab+bc+ca} + \frac{a+b+c}{\sqrt{a^2+b^2+c^2}} \\
&= \frac{(a+b+c)^2}{ab+bc+ca} + \frac{\sqrt{3}(a+b+c)}{\sqrt{a^2+b^2+c^2}} - \frac{(\sqrt{3}-1)(a+b+c)}{\sqrt{a^2+b^2+c^2}} \\
&\ge 2\sqrt[4]{3}\sqrt{\frac{(a+b+c)^3}{(ab+bc+ca)\sqrt{a^2+b^2+c^2}}} - \sqrt{3}(\sqrt{3}-1)
\end{aligned}$$
(theo BĐT Cauchy và nhận xét). Mặt khác theo BĐT Cauchy cho $3$ số dương ta có:
$$(ab+bc+ca)^2(a^2+b^2+c^2) \le \left[\frac{2(ab+bc+ca) + (a^2+b^2+c^2)}{3}\right]^3 = \frac{(a+b+c)^6}{27}$$
$$\Rightarrow (ab+bc+ca)\sqrt{a^2+b^2+c^2} \le \frac{(a+b+c)^3}{3\sqrt{3}}.$$
Suy ra $S \ge 2\sqrt[4]{3}\cdot\sqrt{3\sqrt{3}} - \sqrt{3}(\sqrt{3}-1) = 3 + \sqrt{3}$. Đẳng thức xảy ra khi và chỉ khi $a = b = c$.

### Cách giải 3

Ta có:
$$S = \left(1 - \frac{1}{\sqrt{3}}\right)\left(\frac{a}{b}+\frac{b}{c}+\frac{c}{a}\right) + \frac{1}{\sqrt{3}}\left(\frac{a}{b}+\frac{b}{c}+\frac{c}{a}\right) + \frac{a+b+c}{\sqrt{a^2+b^2+c^2}}.$$
Áp dụng BĐT Cauchy ta có $\left(1 - \dfrac{1}{\sqrt{3}}\right)\left(\dfrac{a}{b}+\dfrac{b}{c}+\dfrac{c}{a}\right) \ge 3 - \sqrt{3}$.

Áp dụng BĐT Schwarz ta có $\dfrac{1}{\sqrt{3}}\left(\dfrac{a}{b}+\dfrac{b}{c}+\dfrac{c}{a}\right) \ge \dfrac{(a+b+c)^2}{\sqrt{3}(ab+bc+ca)}$.

Áp dụng BĐT Cauchy ta có $\dfrac{(a+b+c)^2}{\sqrt{3}(ab+bc+ca)} + \sqrt{3} \ge \dfrac{2(a+b+c)}{\sqrt{ab+bc+ca}}$.

Áp dụng BĐT Bunyakovsky và Schwarz ta có:
$$\frac{2(a+b+c)}{\sqrt{ab+bc+ca}} + \frac{a+b+c}{\sqrt{a^2+b^2+c^2}} \ge \frac{9(a+b+c)}{2\sqrt{ab+bc+ca} + \sqrt{a^2+b^2+c^2}} \ge \frac{9(a+b+c)}{\sqrt{3\left[a^2+b^2+c^2 + 2(ab+bc+ca)\right]}} = 3\sqrt{3}.$$
Từ các BĐT trên suy ra $S \ge (3 - \sqrt{3}) + (3\sqrt{3} - \sqrt{3}) = 3 + \sqrt{3}$.

### Cách giải 4

Áp dụng BĐT Bunyakovsky ta có $(ab+bc+ca)\left(\dfrac{a}{b}+\dfrac{b}{c}+\dfrac{c}{a}\right) \ge (a+b+c)^2$, suy ra:
$$\frac{a}{b}+\frac{b}{c}+\frac{c}{a} - 3 \ge \frac{(a+b+c)^2}{ab+bc+ca} - 3 = \frac{(a-b)^2+(b-c)^2+(c-a)^2}{2(ab+bc+ca)}.$$
Mà
$$\frac{a+b+c}{\sqrt{a^2+b^2+c^2}} - \sqrt{3} = \frac{(a+b+c)^2 - 3(a^2+b^2+c^2)}{\sqrt{a^2+b^2+c^2}\left[a+b+c + \sqrt{3}\sqrt{a^2+b^2+c^2}\right]} = -\frac{(a-b)^2+(b-c)^2+(c-a)^2}{\sqrt{a^2+b^2+c^2}\left[a+b+c + \sqrt{3}\sqrt{a^2+b^2+c^2}\right]},$$
nên:
$$\begin{aligned}
S - 3 - \sqrt{3} &\ge \left[(a-b)^2+(b-c)^2+(c-a)^2\right]\left[\frac{1}{2(ab+bc+ca)} - \frac{1}{\sqrt{a^2+b^2+c^2}\left(a+b+c+\sqrt{3}\sqrt{a^2+b^2+c^2}\right)}\right] \\
&\ge \left[(a-b)^2+(b-c)^2+(c-a)^2\right]\left[\frac{1}{2(ab+bc+ca)} - \frac{1}{\sqrt{ab+bc+ca}\cdot 2\sqrt{3(ab+bc+ca)}}\right] \ge 0
\end{aligned}$$
(luôn đúng vì $a^2+b^2+c^2 \ge ab+bc+ca$ và $a+b+c \ge \sqrt{3(ab+bc+ca)}$). Vậy $S \ge 3 + \sqrt{3}$. Đẳng thức xảy ra khi và chỉ khi $a = b = c$.

*Trương Quang An (Xã Nghĩa Thắng, huyện Tư Nghĩa, Quảng Ngãi)*

*Nhận xét.* Ngoài $4$ cách giải của tác giả Trương Quang An, Tòa soạn không nhận được lời giải nào của các bạn gửi về. *Lê Mai (Hà Nội)*

---

## Bài toán đề nghị (Bài toán 11)

*Mời các bạn gửi Bài toán 11 sau đây về Tòa soạn TH&TT trước ngày 31.3.2018.*

**Bài toán 11.** Cho đường tròn $(O)$, hai đường kính $AB$ và $CD$ vuông góc với nhau. Trên các đoạn thẳng $OD$ và $OC$ lần lượt lấy các điểm $M, N$ sao cho $CN = OM$. Đường thẳng $AM$ cắt $(O)$ tại $P$. Chứng minh rằng $\widehat{ANP} = 90^\circ$.

*Nguyễn Đức Tấn (TP. Hồ Chí Minh)*
