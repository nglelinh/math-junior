---
layout: thtt_article
title: "Về việc ước lượng giá trị một biểu thức giữa các cạnh một tam giác"
slug: "10-ve-viec-uoc-luong-gia-tri-mot-bieu-thuc-giua-cac-canh-mot-tam-giac"
section: "Bạn đọc tìm tòi"
author: "Trịnh Xuân Tình, Đỗ Văn Đức"
issue: 297
month: "03"
year: 2002
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/297/10-ve-viec-uoc-luong-gia-tri-mot-bieu-thuc-giua-cac-canh-mot-tam-giac/
---

*LTS: Trong tạp chí THTT số 292 (10/2001) tác giả Trần Tuấn Điệp đã giới thiệu lời giải Bài toán 1 dưới đây trong đề thi tuyển sinh vào trường ĐH Vinh năm 2001 cùng với sự phân tích các cách giải.*

*Trong bài viết này kí hiệu $a, b, c$ là độ dài ba cạnh của một tam giác và chu vi $2p = a + b + c$.*

**Bài 1.** Chứng minh rằng với $2p = 3$ thì
$$3a^2 + 3b^2 + 3c^2 + 4abc \ge 13. \qquad (1)$$

**Bài 2.** Chứng minh rằng với $2p = 2$ thì
$$\frac{52}{27} \le a^2 + b^2 + c^2 + 2abc < 2. \qquad (2)$$

*Bài 2 chính là bài T3/213 và lời giải đã đăng trên THTT số 217 (7/1995).*

*Tòa soạn đã nhận được thư của các bạn Trịnh Xuân Tình (GV toán trường THPT Phú Xuyên B, Hà Tây) và bạn Đỗ Văn Đức (GV toán trường THPT chuyên Lương Văn Tụy, Ninh Bình) trong đó chứng minh kết quả của các bài toán tổng quát hơn dưới đây, đồng thời cũng nêu lời bàn thêm của TS Nguyễn Việt Hải.*

**Bài 3.** *(của bạn Trịnh Xuân Tình)* Chứng minh rằng:
$$\frac{52}{27}p^2 \le a^2 + b^2 + c^2 + \frac{2abc}{p} < 2p^2. \qquad (2')$$

**Giải:** Áp dụng BĐT Côsi ta được:
$$0 < (p - a)(p - b)(p - c) \le \left(\frac{p - a + p - b + p - c}{3}\right)^3 = \frac{p^3}{27}$$
$$\iff 0 < p^3 - p^2(a + b + c) + p(ab + bc + ca) - abc \le \frac{p^3}{27}$$
$$\iff p^3 < p(ab + bc + ca) - abc \le \frac{28}{27}p^3$$
$$\iff 2p^3 < p\big((a + b + c)^2 - (a^2 + b^2 + c^2)\big) - 2abc \le \frac{56}{27}p^3$$
$$\iff 2p^3 < 4p^3 - p(a^2 + b^2 + c^2) - 2abc \le \frac{56}{27}p^3$$
$$\iff \frac{52}{27}p^2 \le a^2 + b^2 + c^2 + \frac{2abc}{p} < 2p^2.$$

**Bài 4.** *(của bạn Đỗ Văn Đức)* Chứng minh rằng với $2p = 3$, và số thực $k$:
a) Nếu $k \le \dfrac{9}{2}$ thì $3a^2 + 3b^2 + 3c^2 + kabc \ge 9 + k$ *(dấu bằng khi $a = b = c = 1$)* $(4a)$.
b) Nếu $k \ge \dfrac{36}{5}$ thì $3a^2 + 3b^2 + 3c^2 + kabc \le 9 + k$ $(4b)$.

**Giải:** Dễ chứng minh rằng:
$$3a^2 + 3b^2 + 3c^2 + kabc - 3c^2 - 6\left(\frac{a + b}{2}\right)^2 - kc\left(\frac{a + b}{2}\right)^2 = \frac{1}{4}(a - b)^2(6 - kc). \qquad (5)$$

a) Nếu $k \le 0$ thì
$$3a^2 + 3b^2 + 3c^2 + kabc \ge (a + b + c)^2 + k\left(\frac{a + b + c}{3}\right)^3 = 9 + k \implies \text{có } (4a).$$
Giả sử $c \le b \le a$ và $a + b + c = 3$ thì $0 < c \le 1$.
Nếu $0 < k \le \dfrac{9}{2}$ thì $kc \le \dfrac{9}{2} \cdot 1 < 6 \implies$ vế phải $(5)$ không âm. Từ đó:
$$3a^2 + 3b^2 + 3c^2 + kabc \ge 3c^2 + 6\left(\frac{3 - c}{2}\right)^2 + kc\left(\frac{3 - c}{2}\right)^2 = 9 + k + \frac{1}{4}(c - 1)^2(kc + 18 - 4k) \ge 9 + k$$
(do $2k \le 9$), suy ra có $(4a)$.

b) Giả sử $a \le b \le c$ và $a + b + c = 3$ thì $1 \le c < \dfrac{3}{2}$. Nếu $k \ge \dfrac{36}{5}$ thì $kc \ge \dfrac{36}{5} \cdot 1 > 6 \implies$ vế phải $(5)$ không dương. Từ đó có:
$$3a^2 + 3b^2 + 3c^2 + kabc \le 3c^2 + 6\left(\frac{3 - c}{2}\right)^2 + kc\left(\frac{3 - c}{2}\right)^2 = 9 + k + \frac{1}{4}(c - 1)^2(kc + 18 - 4k) \le 9 + k$$
(do $18 + kc - 4k < 18 + \dfrac{3}{2}k - 4k = 18 - \dfrac{5}{2}k \le 0$), suy ra có $(4b)$.

## Lời bàn thêm

Có thể sử dụng cách biến đổi của bạn Đỗ Văn Đức để ước lượng giá trị biểu thức
$$f = a^2 + b^2 + c^2 + tabc, \quad \text{trong đó } t \text{ là tham số.}$$

**Bài 5.** Chứng minh rằng với số dương $t$:
a) Nếu $\dfrac{9}{4p} \le t \le \dfrac{9}{3p}$ thì $a^2 + b^2 + c^2 + tabc > 2p^2$ $(6a)$.
b) Nếu $t \le \dfrac{9}{4p}$ thì $a^2 + b^2 + c^2 + tabc \ge \dfrac{4}{3}p^2 + \dfrac{8}{27}p^3 t$ $(6b)$.
c) Nếu $t \ge \dfrac{18}{5p}$ thì $a^2 + b^2 + c^2 + tabc \le \dfrac{4}{3}p^2 + \dfrac{8}{27}p^3 t$ $(6c)$.

**Giải:** Dễ chứng minh rằng
$$4(a^2 + b^2 + tabc) = (a + b)^2(2 + tc) + (a - b)^2(2 - tc)$$
hay $4f = 4c^2 + (2p - c)^2(2 + tc) + (a - b)^2(2 - tc)$, viết lại dưới hai dạng:
$$4f = 8p^2 + tc\left(c - 2p + \frac{3}{t}\right)^2 + c\left(4p - \frac{9}{t}\right) + (a - b)^2(2 - tc) \qquad (7a)$$
$$4f = \frac{16}{3}p^2 + \frac{32}{27}p^3 t + \left(c - \frac{2p}{3}\right)^2\left(tc + 6 - \frac{8}{3}pt\right) + (a - b)^2(2 - tc). \qquad (7b)$$

a) Nếu $\dfrac{9}{4p} \le t \le \dfrac{9}{3p}$, xét $c$ là cạnh ngắn nhất thì $c \le \dfrac{2p}{3} \implies tc \le \dfrac{9}{3p} \cdot \dfrac{2p}{3} = 2$ và $4p - \dfrac{9}{t} \ge 0$ nên từ $(7a)$ suy ra $4f > 8p^2$, tức là có $(6a)$.

b) Nếu $t \le \dfrac{9}{4p}$, xét $c$ là cạnh ngắn nhất thì $c \le \dfrac{2p}{3} \implies tc \le \dfrac{9}{4p} \cdot \dfrac{2p}{3} = \dfrac{3}{2} < 2$ và $\dfrac{8}{3}pt \le \dfrac{8p}{3} \cdot \dfrac{9}{4p} = 6$ nên từ $(7b)$ suy ra $4f \ge \dfrac{16}{3}p^2 + \dfrac{32}{27}p^3 t$, tức là có $(6b)$.

c) Nếu $t \ge \dfrac{18}{5p}$, xét $c$ là cạnh dài nhất thì $\dfrac{2p}{3} \le c < p \implies tc \ge \dfrac{18}{5p} \cdot \dfrac{2p}{3} = \dfrac{12}{5} > 2$ và $t\left(\dfrac{8p}{3} - c\right) > t\left(\dfrac{8p}{3} - p\right) \ge \dfrac{18}{5p} \cdot \dfrac{5p}{3} = 6$ nên từ $(7b)$ suy ra $4f \le \dfrac{16}{3}p^2 + \dfrac{32}{27}p^3 t$, tức là có $(6c)$.
