---
layout: thtt_article
title: "Thiết lập các bất đẳng thức từ các hằng đẳng thức và áp dụng"
slug: "02-thiet-lap-cac-bat-dang-thuc-tu-cac-hang-dang-thuc-va-ap-dung"
section: "Dành cho Trung học cơ sở"
author: "Chu Tuấn (GV THCS Nguyễn Thượng Hiền, Hà Nội)"
issue: 434
month: "8"
year: 2013
magazine_pages: "3–6"
pages: "3–6"
lang: vi
permalink: /thtt/434/02-thiet-lap-cac-bat-dang-thuc-tu-cac-hang-dang-thuc-va-ap-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/434/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở — Thiết lập các bất đẳng thức từ các hằng đẳng thức và áp dụng">
</figure>

Bài viết này chúng tôi xin trình bày một số bất đẳng thức (BĐT) được thiết lập từ các hằng đẳng thức đáng nhớ trong SGK Toán 8, với các bước biến đổi tự nhiên, nhuần nhuyễn và ngắn gọn.

Thu được các hệ quả (HQ) là các BĐT dạng $(A(x))^2 + m \ge m, \forall A(x)$. Các HQ này có vai trò là các BĐT trung gian làm công cụ để sáng tạo và chứng minh nhiều BĐT khác nhau.

## I. THIẾT LẬP CÁC BẤT ĐẲNG THỨC TỪ CÁC HẰNG ĐẲNG THỨC

1) Từ các hằng đẳng thức $(a+b)^2 = a^2 + 2ab + b^2$ và $(a-b)^2 = a^2 - 2ab + b^2$, ta có các hệ quả:

- **HQ 1.** $a^2 + b^2 = (a-b)^2 + 2ab \ge 2ab$.
- **HQ 2.** $2(a^2+b^2) = (a+b)^2 + (a-b)^2 \ge (a+b)^2$.
- **HQ 3.** $4ab = (a+b)^2 - (a-b)^2 \le (a+b)^2$.
- **HQ 4.** $m(a^2+b^2) + nab = \dfrac{2m+n}{4}(a+b)^2 + \dfrac{2m-n}{4}(a-b)^2$.
  Biến đổi vế trái bằng cách áp dụng HQ 2 và HQ 3 ta được:
  $$\text{VT} = \frac{m}{2}(a+b)^2 + \frac{m}{2}(a-b)^2 + \frac{n}{4}(a+b)^2 - \frac{n}{4}(a-b)^2 = \frac{2m+n}{4}(a+b)^2 + \frac{2m-n}{4}(a-b)^2 = \text{VP}.$$
- **HQ 5.** $(a^2+b^2)(x^2+y^2) = (ax+by)^2 + (ay-bx)^2 \ge (ax+by)^2$.
- **HQ 6.** $\dfrac{1}{a} + \dfrac{1}{b} = \dfrac{(a-b)^2}{ab(a+b)} + \dfrac{4}{a+b} \ge \dfrac{4}{a+b}$, với mọi $a > 0, b > 0$.
- **HQ 7.** $\dfrac{x^2}{a} + \dfrac{y^2}{b} = \dfrac{(bx-ay)^2}{ab(a+b)} + \dfrac{(x+y)^2}{a+b} \ge \dfrac{(x+y)^2}{a+b}$, với mọi $a > 0, b > 0$.
- **HQ 8.** $a^3 + b^3 = (a+b)(a-b)^2 + ab(a+b) \ge ab(a+b)$, với mọi $a \ge 0, b \ge 0$.

2) Từ các hằng đẳng thức $(a+b+c)^2 = a^2+b^2+c^2 + 2(ab+bc+ca)$ và $(a-b)^2 + (b-c)^2 + (c-a)^2 = 2(a^2+b^2+c^2) - 2(ab+bc+ca)$, thu được:

- **HQ 9.** $a^2+b^2+c^2 = \dfrac{1}{2}\big((a-b)^2+(b-c)^2+(c-a)^2\big) + (ab+bc+ca) \ge ab+bc+ca$.
- **HQ 10.** $3(a^2+b^2+c^2) = (a-b)^2+(b-c)^2+(c-a)^2 + (a+b+c)^2 \ge (a+b+c)^2$.
- **HQ 11.** $(a+b+c)^2 = \dfrac{1}{2}\big((a-b)^2+(b-c)^2+(c-a)^2\big) + 3(ab+bc+ca) \ge 3(ab+bc+ca)$.
- **HQ 12.** $(ab+bc+ca)^2 \ge 3abc(a+b+c)$.
- **HQ 13.** $a^3+b^3+c^3 = \dfrac{1}{2}(a+b+c)\big((a-b)^2+(b-c)^2+(c-a)^2\big) + 3abc \ge 3abc$, với mọi $a \ge 0, b \ge 0, c \ge 0$.
- **HQ 14.** $(a+b+c)(ab+bc+ca) = 9abc + a(b-c)^2 + b(c-a)^2 + c(a-b)^2 \ge 9abc$, $\forall a \ge 0, b \ge 0, c \ge 0$.
- **HQ 15.** $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = \dfrac{1}{a+b+c}\left(\dfrac{(a-b)^2}{ab} + \dfrac{(b-c)^2}{bc} + \dfrac{(c-a)^2}{ca}\right) + \dfrac{9}{a+b+c} \ge \dfrac{9}{a+b+c}$, $\forall a > 0, b > 0, c > 0$.
- **HQ 16.** Với $a > 0, b > 0, c > 0$ ta có
  $$\frac{x^2}{a} + \frac{y^2}{b} + \frac{z^2}{c} = \frac{(ay-bx)^2}{ab(a+b+c)} + \frac{(bz-cy)^2}{bc(a+b+c)} + \frac{(cx-az)^2}{ca(a+b+c)} + \frac{(x+y+z)^2}{a+b+c} \ge \frac{(x+y+z)^2}{a+b+c}.$$

## II. ÁP DỤNG CÁC HỆ QUẢ TRÊN CHỨNG MINH BẤT ĐẲNG THỨC

**★ Thí dụ 1.** *Chứng minh các bất đẳng thức:*
a) $x^4 + y^4 + z^2 \ge 2\sqrt{2}xyz$, $\forall x > 0, y > 0, z > 0$.
b) $\dfrac{x^2}{y-1} + \dfrac{y^2}{x-1} \ge 8$, $\forall x > 1, y > 1$.

**Lời giải.**
a) Áp dụng HQ 1, ta có $\text{VT} = (x^2-y^2)^2 + (\sqrt{2}xy - z)^2 + 2\sqrt{2}xyz \ge 2\sqrt{2}xyz$. Đẳng thức xảy ra khi $\sqrt{2}x^2 = \sqrt{2}y^2 = z$.
b) Áp dụng HQ 3, ta có
$$\text{VT} = \frac{((x-1)+1)^2}{y-1} + \frac{((y-1)+1)^2}{x-1} \ge 4\left(\frac{x-1}{y-1} + \frac{y-1}{x-1}\right) \ge 8 \quad (\text{do HQ 1}).$$
Đẳng thức xảy ra khi $x = y = 2$. $\blacksquare$

**★ Thí dụ 2.** *Cho $a, b, c$ là độ dài ba cạnh của một tam giác. Chứng minh rằng*
$$\sqrt{a+b-c} + \sqrt{b+c-a} + \sqrt{c+a-b} \le \sqrt{a} + \sqrt{b} + \sqrt{c}.$$

**Lời giải.** Áp dụng HQ 2, ta có $\left(\sqrt{a+b-c} + \sqrt{b+c-a}\right)^2 \le 2(a+b-c+b+c-a) = 4b$, suy ra $\sqrt{a+b-c} + \sqrt{b+c-a} \le 2\sqrt{b}$. Tương tự $\sqrt{b+c-a} + \sqrt{c+a-b} \le 2\sqrt{c}$; $\sqrt{c+a-b} + \sqrt{a+b-c} \le 2\sqrt{a}$. Cộng theo vế các BĐT trên ta được đpcm. Đẳng thức xảy ra khi $a = b = c$. $\blacksquare$

**★ Thí dụ 3.** *Chứng minh rằng với mọi số thực dương $a, b, c, d$ ta có*
$$\frac{a+c}{a+b} + \frac{b+d}{b+c} + \frac{c+a}{c+d} + \frac{d+b}{d+a} \ge 4.$$

**Lời giải.** Biến đổi $\text{VT} = (a+c)\left(\dfrac{1}{a+b} + \dfrac{1}{c+d}\right) + (b+d)\left(\dfrac{1}{b+c} + \dfrac{1}{d+a}\right)$. Áp dụng HQ 6, ta được
$$\text{VT} \ge 4\left(\frac{a+c}{a+b+c+d} + \frac{b+d}{a+b+c+d}\right) = 4.$$
Đẳng thức xảy ra khi $a = b = c = d$. $\blacksquare$

**★ Thí dụ 4.** *Chứng minh rằng với mọi số thực dương $a, b$ ta có*
$$\sqrt[3]{2(a+b)\left(\frac{1}{a}+\frac{1}{b}\right)} \ge \sqrt[3]{\frac{a}{b}} + \sqrt[3]{\frac{b}{a}}.$$

**Lời giải.** Biến đổi kết luận bằng cách nhân hai vế với $\sqrt[3]{ab}$ được $\sqrt[3]{2(a+b)^2} \ge \sqrt[3]{a^2} + \sqrt[3]{b^2}$. Đặt $\sqrt[3]{a} = x, \sqrt[3]{b} = y$ ($x > 0, y > 0$). BĐT trên trở thành $2(x^3+y^3)^2 \ge (x^2+y^2)^3$. Áp dụng HQ 7, ta có
$$x^3 + y^3 = \frac{(x^2)^2}{x} + \frac{(y^2)^2}{y} \ge \frac{(x^2+y^2)^2}{x+y} \Rightarrow 2(x^3+y^3)^2 \ge (x^2+y^2)^3 \frac{2(x^2+y^2)}{(x+y)^2}.$$
Áp dụng HQ 2, ta được $2(x^2+y^2) \ge (x+y)^2 \Rightarrow \dfrac{2(x^2+y^2)}{(x+y)^2} \ge 1$. Suy ra đpcm. Đẳng thức xảy ra khi $a = b$. $\blacksquare$

**★ Thí dụ 5.** *Chứng minh rằng $a^3 + b^3 + c^3 \ge a\sqrt{b+c} + b\sqrt{c+a} + c\sqrt{a+b}$, trong đó $a, b, c$ là các số dương thỏa mãn điều kiện $abc = 2$.*

**Lời giải.** Áp dụng HQ 8, ta có $a^3+b^3 \ge ab(a+b)$; $b^3+c^3 \ge bc(b+c)$; $c^3+a^3 \ge ca(c+a)$. Cộng theo vế các BĐT trên được
$$a^3 + b^3 + c^3 \ge \frac{1}{2}\big(a^2(b+c) + b^2(c+a) + c^2(a+b)\big). \tag{1}$$
Áp dụng HQ 10 vào vế phải của (1), ta có
$$\frac{1}{2}\big(a^2(b+c) + b^2(c+a) + c^2(a+b)\big) \ge \frac{1}{6}\big(a\sqrt{b+c} + b\sqrt{c+a} + c\sqrt{a+b}\big)^2. \tag{2}$$
Áp dụng HQ 13 vào vế phải của (2) thu được
$$a\sqrt{b+c} + b\sqrt{c+a} + c\sqrt{a+b} \ge 3\sqrt[3]{abc\sqrt{(a+b)(b+c)(c+a)}} \ge 3\sqrt[3]{2\sqrt{8abc}} = 6. \tag{3}$$
Từ (1), (2), (3) suy ra đpcm. Đẳng thức xảy ra khi $a = b = c = \sqrt[3]{2}$. $\blacksquare$

**★ Thí dụ 6.** *Chứng minh rằng $xyz \ge 3(x+y+z)$, trong đó $x, y, z$ là các số dương thỏa mãn điều kiện $xyz \ge xy+yz+zx$.*

**Lời giải.** Theo giả thiết và từ HQ 12, ta có $(xyz)^2 \ge (xy+yz+zx)^2 \ge 3xyz(x+y+z)$, suy ra $xyz \ge 3(x+y+z)$. Đẳng thức xảy ra khi $x = y = z = 3$. $\blacksquare$

**★ Thí dụ 7.** *Chứng minh rằng $a^2+b^2+c^2 \ge \sqrt{3}abc$, trong đó $a, b, c$ là các số dương thỏa mãn điều kiện $a+b+c \ge abc$.*

**Lời giải.** BĐT cần chứng minh tương đương với $(a^2+b^2+c^2)^2 \ge 3(abc)^2$. Áp dụng các HQ 9, HQ 12 kết hợp với giả thiết, ta có $a^2+b^2+c^2 \ge ab+bc+ca$, suy ra $(a^2+b^2+c^2)^2 \ge (ab+bc+ca)^2 \ge 3abc(a+b+c) \ge 3(abc)^2$. Đẳng thức xảy ra khi $a = b = c = \sqrt{3}$. $\blacksquare$

**★ Thí dụ 8.** *Chứng minh rằng $ab+bc+ca \ge 9(a+b+c)$, trong đó $a, b, c$ là các số dương thỏa mãn điều kiện $a+b+c = \sqrt{abc}$.*

**Lời giải.** Áp dụng HQ 14, kết hợp với $a+b+c = \sqrt{abc}$, ta có $(ab+bc+ca)(a+b+c) \ge 9abc = 9(a+b+c)^2 \Rightarrow ab+bc+ca \ge 9(a+b+c)$. Đẳng thức xảy ra khi $a = b = c = \sqrt{3}$. $\blacksquare$

**★ Thí dụ 9.** *Chứng minh rằng $a^2+b^2+c^2 + 2\sqrt{3abc} \le 1$, trong đó $a, b, c$ là các số dương thỏa mãn điều kiện $a+b+c = 1$.*

**Lời giải.** Biến đổi kết luận bằng cách thay hằng số $1$ bằng $(a+b+c)^2$, ta được
$$a^2+b^2+c^2 + 2\sqrt{3abc} \le (a+b+c)^2 = a^2+b^2+c^2 + 2(ab+bc+ca) \Leftrightarrow (ab+bc+ca)^2 \ge 3abc.$$
(Đúng theo HQ 12 với $a+b+c=1$). Đẳng thức xảy ra khi $a = b = c = \dfrac{1}{3}$. $\blacksquare$

**★ Thí dụ 10.** *Chứng minh rằng $\dfrac{x^3+y^3+z^3}{3} \ge xyz + \dfrac{3}{4}|(x-y)(y-z)(z-x)|$, $\forall x \ge 0, y \ge 0, z \ge 0$.*

**Lời giải.** Ta có $x^3+y^3+z^3 = \dfrac{1}{2}(x+y+z)\big((x-y)^2+(y-z)^2+(z-x)^2\big) + 3xyz$. BĐT cần chứng minh trở thành
$$\frac{(x+y+z)\big((x-y)^2+(y-z)^2+(z-x)^2\big)}{6} \ge \frac{3}{4}|(x-y)(y-z)(z-x)|.$$
Áp dụng HQ 13 cho hai bộ, mỗi bộ ba số không âm ta có
$$2(x+y+z) = (x+y)+(y+z)+(z+x) \ge |x-y|+|y-z|+|z-x| \ge 3\sqrt[3]{|(x-y)(y-z)(z-x)|} \tag{1}$$
và
$$(x-y)^2+(y-z)^2+(z-x)^2 \ge 3\sqrt[3]{(x-y)^2(y-z)^2(z-x)^2}. \tag{2}$$
Nhân theo vế của (1) với (2) thu được đpcm. Đẳng thức xảy ra khi $x = y = z$. $\blacksquare$

**★ Thí dụ 11.** *Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{1}{a^2(b+c)} + \dfrac{1}{b^2(c+a)} + \dfrac{1}{c^2(a+b)}$, trong đó $a, b, c$ là các số dương thỏa mãn điều kiện $abc = 1$.*

**Lời giải.** Thay hằng số $1$ bằng $a^2b^2c^2$, ta được $P = \dfrac{(bc)^2}{b+c} + \dfrac{(ca)^2}{c+a} + \dfrac{(ab)^2}{a+b}$. Áp dụng các HQ 16, HQ 12 kết hợp với $abc = 1$, ta được
$$P \ge \frac{(ab+bc+ca)^2}{2(a+b+c)} \ge \frac{3abc(a+b+c)}{2(a+b+c)} = \frac{3}{2};$$
$P = \dfrac{3}{2}$ khi và chỉ khi $a = b = c = 1$. Vậy $\min P = \dfrac{3}{2}$ đạt được tại $a = b = c = 1$. $\blacksquare$

## Bài tập

1. Chứng minh rằng $1 + \dfrac{3}{a+b+c} \ge \dfrac{6}{ab+bc+ca}$, $\forall a, b, c > 0, abc = 1$.
2. Chứng minh rằng với mọi $a, b, c$ dương ($abc = 1$) thì $a^3+b^3+c^3 \ge a+b+c \ge \dfrac{1}{a}+\dfrac{1}{b}+\dfrac{1}{c}$.
3. Chứng minh rằng $\dfrac{1}{a^2}+\dfrac{1}{b^2}+\dfrac{1}{c^2} \ge a^2+b^2+c^2$, $\forall a, b, c > 0; a+b+c = 3$.
4. Chứng minh rằng $\dfrac{27}{4}(x+y)(y+z)(z+x) \ge (\sqrt{x+y}+\sqrt{y+z}+\sqrt{z+x})^2 \ge 6\sqrt{3}$, $\forall x, y, z > 0; xy+yz+zx = 1$.
5. Cho các số thực dương $a, b, c$ thỏa mãn $a+b+c = 1$. Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{1}{2+4a} + \dfrac{1}{3+9b} + \dfrac{1}{6+36c}$.
