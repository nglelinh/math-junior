---
layout: thtt_article
title: "Ứng dụng của một hệ thức truy hồi"
slug: "01-ung-dung-cua-mot-he-thuc-truy-hoi"
section: "Dành cho Trung học Cơ sở"
author: "Nguyễn Tiên Tiến"
issue: 539
month: 5
year: 2022
magazine_pages: "1–4"
pages: "1–4"
lang: vi
permalink: /thtt/539/01-ung-dung-cua-mot-he-thuc-truy-hoi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/photos/sec-danh-cho-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

*NGUYỄN TIÊN TIẾN (GV THPT Gia Viễn B, Ninh Bình)*

Bài viết này, chúng tôi giới thiệu về ứng dụng của một hệ thức truy hồi liên quan đến nghiệm của phương trình bậc ba có dạng đặc biệt trong giải một số bài toán thường gặp trong các kỳ thi chọn học sinh giỏi lớp 9 và thi tuyển sinh lớp 10 THPT.

## I. Mở đầu

Cho ba số thực $a, b, c$ có tổng bằng $0$. Ta có $a, b, c$ là ba nghiệm của phương trình:
$$(x - a)(x - b)(x - c) = 0$$
$$\Leftrightarrow x^3 - (a + b + c)x^2 + (ab + bc + ca)x - abc = 0$$
$$\Leftrightarrow x^3 + (ab + bc + ca)x - abc = 0 \quad (*).$$

Giả sử $\alpha = ab + bc + ca$ và $\beta = abc$ thì $(*)$ trở thành $x^3 + \alpha x - \beta = 0$.

Đặt $S_n = a^n + b^n + c^n$, với $n$ là số nguyên dương thì ta có hệ thức truy hồi:
$$S_{n+3} + \alpha S_{n+1} - \beta S_n = 0 \quad \text{hay} \quad S_{n+3} = -\alpha S_{n+1} + \beta S_n.$$

Ta có: $S_1 = 0$;
$$S_2 = (a + b + c)^2 - 2(ab + bc + ca) = -2\alpha$$
và
$$S_3 = -\alpha S_1 + 3\beta = 3\beta.$$

Từ hệ thức truy hồi trên, chúng ta tính được:
$$S_4 = -\alpha S_2 + \beta S_1 = 2\alpha^2;$$
$$S_5 = -\alpha S_3 + \beta S_2 = -5\alpha\beta;$$
$$S_6 = -\alpha S_4 + \beta S_3 = -2\alpha^3 + 3\beta^2;$$
$$S_7 = -\alpha S_5 + \beta S_4 = 7\alpha^2\beta;$$
$$S_8 = -\alpha S_6 + \beta S_5 = 2\alpha^4 - 8\alpha\beta^2;$$
$$S_9 = -\alpha S_7 + \beta S_6 = 3\beta^3 - 9\alpha^3\beta;$$
$$S_{10} = -\alpha S_8 + \beta S_7 = 15\alpha^2\beta^2 - 2\alpha^5;$$
$$S_{11} = -\alpha S_9 + \beta S_8 = 11\alpha^4\beta - 11\alpha\beta^3.$$

## II. Một số kết quả

Từ những tính toán trên, với ba số thực $a, b, c$ thỏa mãn $a + b + c = 0$, chúng ta có một số kết quả sau đây:

- **Kết quả 1.** $a^2 + b^2 + c^2 = -2(ab + bc + ca)$.
  *Lưu ý.* Từ kết quả này, ta có nhận xét: *Nếu $a + b + c = 0$ thì $ab + bc + ca \le 0$.*
- **Kết quả 2.** $a^3 + b^3 + c^3 = 3abc$.
- **Kết quả 3.** $a^4 + b^4 + c^4 = 2(ab + bc + ca)^2$.
- **Kết quả 4.** $a^5 + b^5 + c^5 = -5(ab + bc + ca)abc$.
- **Kết quả 5.** $a^6 + b^6 + c^6 = 3a^2b^2c^2 - 2(ab + bc + ca)^3$.
- **Kết quả 6.** $a^7 + b^7 + c^7 = 7(ab + bc + ca)^2 abc$.
- **Kết quả 7.** $a^8 + b^8 + c^8 = 2(ab + bc + ca)^4 - 8a^2b^2c^2(ab + bc + ca)$.
- **Kết quả 8.** $a^9 + b^9 + c^9 = 3a^3b^3c^3 - 9abc(ab + bc + ca)^3$.
- **Kết quả 9.** $a^{10} + b^{10} + c^{10} = 15a^2b^2c^2(ab + bc + ca)^2 - 2(ab + bc + ca)^5$.
- **Kết quả 10.** $a^{11} + b^{11} + c^{11} = 11abc(ab + bc + ca)^4 - 11a^3b^3c^3(ab + bc + ca)$.

## III. Áp dụng

Sau đây chúng ta vận dụng những kết quả trên để giải một số bài toán điển hình.

**Thí dụ 1.** *Cho ba số thực $a, b, c$ có tổng bằng không. Chứng minh rằng:*
a) $(a^2 + b^2 + c^2)^2 = 2(a^4 + b^4 + c^4)$.
b) $\dfrac{a^2 + b^2 + c^2}{2} \cdot \dfrac{a^3 + b^3 + c^3}{3} = \dfrac{a^5 + b^5 + c^5}{5}$.
c) $\dfrac{a^2 + b^2 + c^2}{2} \cdot \dfrac{a^5 + b^5 + c^5}{5} = \dfrac{a^7 + b^7 + c^7}{7}$.

**Lời giải.**
a) **Cách 1.** Ta có $a + b + c = 0$ nên $c = -(a + b)$. Do đó $c^2 = (a + b)^2 = a^2 + 2ab + b^2$ và $c^4 = a^4 + 4a^3b + 6a^2b^2 + 4ab^3 + b^4$. Suy ra:
$$(a^2 + b^2 + c^2)^2 = a^4 + b^4 + c^4 + 2a^2b^2 + 2b^2c^2 + 2c^2a^2 = a^4 + b^4 + c^4 + 2a^2b^2 + 2(a^2 + b^2)c^2$$
$$= a^4 + b^4 + c^4 + 2a^2b^2 + 2(a^2 + b^2)(a^2 + b^2 + 2ab)$$
$$= a^4 + b^4 + c^4 + 2a^2b^2 + 2(a^2 + b^2)^2 + 4ab(a^2 + b^2)$$
$$= 2(a^4 + b^4) + c^4 + a^4 + 6a^2b^2 + 4a^3b + 4ab^3 + b^4 = 2(a^4 + b^4 + c^4).$$

**Cách 2.** Theo kết quả 1 và kết quả 3, ta có:
$$(a^2 + b^2 + c^2)^2 = 4(ab + bc + ca)^2 = 2(a^4 + b^4 + c^4).$$

b) Từ kết quả 1, kết quả 2 và kết quả 4, ta có:
$$\frac{a^2 + b^2 + c^2}{2} = -(ab + bc + ca); \quad \frac{a^3 + b^3 + c^3}{3} = abc$$
và $\dfrac{a^5 + b^5 + c^5}{5} = -abc(ab + bc + ca)$. Do đó:
$$\frac{a^2 + b^2 + c^2}{2} \cdot \frac{a^3 + b^3 + c^3}{3} = -abc(ab + bc + ca) = \frac{a^5 + b^5 + c^5}{5}.$$

c) Từ kết quả 1, kết quả 4, kết quả 6, ta có:
$$\frac{a^2 + b^2 + c^2}{2} = -(ab + bc + ca); \quad \frac{a^5 + b^5 + c^5}{5} = -abc(ab + bc + ca)$$
và $\dfrac{a^7 + b^7 + c^7}{7} = abc(ab + bc + ca)^2$. Do đó:
$$\frac{a^2 + b^2 + c^2}{2} \cdot \frac{a^5 + b^5 + c^5}{5} = abc(ab + bc + ca)^2 = \frac{a^7 + b^7 + c^7}{7}.$$

**Thí dụ 2.** *Cho $a, b, c$ là ba số thực đôi một phân biệt thỏa mãn $2a^3 + 1 = 5a$; $2b^3 + 1 = 5b$ và $2c^3 + 1 = 5c$. Tính giá trị của các biểu thức:*
a) $M = \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}$.
b) $N = a^2 + b^2 + c^2$.
c) $P = a^5 + b^5 + c^5$.

**Lời giải.** Từ giả thiết ta có $a, b, c$ là ba nghiệm của phương trình:
$$2x^3 + 1 = 5x \quad \text{hay} \quad x^3 - \frac{5}{2}x + \frac{1}{2} = 0.$$
Từ đây ta có: $a + b + c = 0$; $ab + bc + ca = \alpha = -\dfrac{5}{2}$ và $abc = \beta = -\dfrac{1}{2}$.

a) Ta có: $M = \dfrac{ab + bc + ca}{abc} = 5$.
b) Áp dụng kết quả 1 thì $N = -2\alpha = 5$.
c) Áp dụng kết quả 4 thì:
$$P = -5abc(ab + bc + ca) = -\frac{25}{4}.$$

**Thí dụ 3.** *Cho $a, b, c$ là ba số thực đôi một phân biệt thỏa mãn $a^3 - 12a = b^3 - 12b = c^3 - 12c$. Tính giá trị của biểu thức $S = a^4 + b^4 + c^4$.*

**Lời giải.** Đặt $a^3 - 12a = b^3 - 12b = c^3 - 12c = m$. Nhận thấy $a, b, c$ là ba nghiệm của phương trình:
$$x^3 - 12x - m = 0 \quad \text{hay} \quad x^3 = 12x + m.$$
Ta có: $a + b + c = 0$ và $ab + bc + ca = -12$. Theo kết quả 3, ta có:
$$S = 2(ab + bc + ca)^2 = 2 \cdot (-12)^2 = 288.$$

**Thí dụ 4.** *Cho $x, y, z$ là các số nguyên đôi một khác nhau và $A = (x - y)^7 + (y - z)^7 + (z - x)^7$. Chứng minh rằng $A$ chia hết cho $7(x^2 + y^2 + z^2 - xy - yz - zx)$.*

**Lời giải.** Ta có $(x - y) + (y - z) + (z - x) = 0$ nên áp dụng kết quả 6, ta có:
$$A = 7(x - y)(y - z)(z - x)\big[(x - y)(y - z) + (y - z)(z - x) + (z - x)(x - y)\big]^2.$$
Mặt khác:
$$(x - y)(y - z) + (y - z)(z - x) + (z - x)(x - y) = -(x^2 + y^2 + z^2 - xy - yz - zx).$$
Vậy $A$ chia hết cho $7(x^2 + y^2 + z^2 - xy - yz - zx)$.

**Thí dụ 5.** *Giải phương trình $(x - 3)^5 + (2x - 1)^5 + (4 - 3x)^5 = 0$.*

**Lời giải.** Nhận thấy $(x - 3) + (2x - 1) + (4 - 3x) = 0$ và
$$(x - 3)(2x - 1) + (2x - 1)(4 - 3x) + (4 - 3x)(x - 3) = -(7x^2 - 17x + 13).$$
Do đó, áp dụng kết quả 4, ta có:
$$(x - 3)^5 + (2x - 1)^5 + (4 - 3x)^5 = 5(x - 3)(2x - 1)(4 - 3x)(7x^2 - 17x + 13).$$
Suy ra:
$$(x - 3)^5 + (2x - 1)^5 + (4 - 3x)^5 = 0 \Leftrightarrow \left[\begin{aligned} &(x - 3)(2x - 1)(4 - 3x) = 0 \\ &7x^2 - 17x + 13 = 0 \end{aligned}\right.$$
$$\Leftrightarrow (x - 3)(2x - 1)(4 - 3x) = 0 \quad (\text{do } 7x^2 - 17x + 13 = 0 \text{ vô nghiệm})$$
$$\Leftrightarrow x = \frac{1}{2}; \ x = \frac{4}{3}; \ x = 3.$$
Vậy tập nghiệm của phương trình là $\left\{\dfrac{1}{2}; \dfrac{4}{3}; 3\right\}$.

**Thí dụ 6.** *Giải hệ phương trình*
$$\begin{cases} x + y + z = 0 \\ x^2 + y^2 + z^2 = 14 \\ x^5 + y^5 + z^5 = 210. \end{cases}$$

**Lời giải.** Đặt $\alpha = xy + yz + zx$ và $\beta = xyz$. Vì $x + y + z = 0$ nên theo kết quả 1, kết quả 4, ta có:
$$x^2 + y^2 + z^2 = -2(xy + yz + zx) \quad \text{và} \quad x^5 + y^5 + z^5 = -5xyz(xy + yz + zx).$$
Do đó, hệ phương trình đã cho được viết lại thành:
$$\begin{cases} x + y + z = 0 \\ -2(xy + yz + zx) = 14 \\ -5xyz(xy + yz + zx) = 210 \end{cases} \Leftrightarrow \begin{cases} x + y + z = 0 \\ xy + yz + zx = -7 \\ xyz = 6 \end{cases}$$
*(Lưu ý bản in gốc ghi $5xyz(xy+yz+zx)=210 \Rightarrow xyz=-6$; khi giải $t^3 - 7t + 6 = 0 \Leftrightarrow (t-1)(t-2)(t+3) = 0 \Leftrightarrow t = 1; t = 2; t = -3$ thì $xyz = -6$, tương ứng $x^5+y^5+z^5 = -5(-6)(-7) = -210$; với hệ $t^3 - 7t + 6 = 0$ cho nghiệm $(1;2;-3)$ và các hoán vị).*

Suy ra $x, y, z$ là các nghiệm của phương trình:
$$t^3 - 7t + 6 = 0 \Leftrightarrow (t - 1)(t - 2)(t + 3) = 0 \Leftrightarrow t = 1; \ t = 2; \ t = -3.$$
Vậy hệ phương trình đã cho có 6 nghiệm là:
$$(1; 2; -3), \ (1; -3; 2), \ (2; 1; -3), \ (2; -3; 1), \ (-3; 1; 2) \ \text{và} \ (-3; 2; 1).$$

## IV. Bài tập tự luyện

**Bài 1.**
a) *(Trích trong Tạp chí Kvant, tháng 03, năm 2012).* Chứng minh rằng nếu $a + b + c = 0$ thì $(a^2 + b^2 + c^2)^2 = 2(a^4 + b^4 + c^4)$.
b) *(Trích đề TS lớp 10 chuyên Toán, năm học 2006 – 2007, Sở GD&ĐT Ninh Bình).* Chứng minh rằng nếu $x + y + z = 0$ thì $2(x^5 + y^5 + z^5) = 5xyz(x^2 + y^2 + z^2)$.
c) Chứng minh rằng nếu $x + y + z = 0$ thì $2(x^7 + y^7 + z^7) = 7xyz(x^4 + y^4 + z^4)$.

**Bài 2.** Cho các số thực $a, b, c$ thỏa mãn $a + b + c = 0$. Chứng minh rằng:
a) $\dfrac{a^7 + b^7 + c^7}{7} = 2 \cdot \dfrac{a^3 + b^3 + c^3}{3} \cdot \dfrac{a^4 + b^4 + c^4}{4}$.
b) $\dfrac{a^6 + b^6 + c^6}{6} = \dfrac{1}{3}\left(\dfrac{a^2 + b^2 + c^2}{2}\right)^3 + \dfrac{1}{2}\left(\dfrac{a^3 + b^3 + c^3}{3}\right)^2$.
c) $a^6 + b^6 + c^6 = 4 \cdot \dfrac{a^2 + b^2 + c^2}{2} \cdot \dfrac{a^4 + b^4 + c^4}{4} + 3\left(\dfrac{a^3 + b^3 + c^3}{3}\right)^2$.
d) $\dfrac{a^{11} + b^{11} + c^{11}}{11} = \dfrac{a^5 + b^5 + c^5}{5} \times \left[2 \cdot \dfrac{a^2 + b^2 + c^2}{2} \cdot \dfrac{a^4 + b^4 + c^4}{4} + \left(\dfrac{a^3 + b^3 + c^3}{3}\right)^2\right]$.

**Bài 3.** *(Trích đề TS lớp 10 chuyên Toán, năm học 1999 – 2000, ĐHKHTN – ĐHQG Hà Nội).* Cho các số thực $a, b, c$ thỏa mãn
$$\begin{cases} a + b + c = 0 \\ a^2 + b^2 + c^2 = 14. \end{cases}$$
Hãy tính giá trị của biểu thức $P = 1 + a^4 + b^4 + c^4$.

**Bài 4.** *(Trích đề thi HSG Toán 9, năm học 2020 – 2021, Sở GD&ĐT Thanh Hóa).* Cho các số thực $x, y, z$ đôi một khác nhau thỏa mãn $x^3 = 3x - 1$, $y^3 = 3y - 1$ và $z^3 = 3z - 1$. Tính giá trị của biểu thức $S = x^2 + y^2 + z^2$.

**Bài 5.** *(Trích trong Tạp chí Kvant, tháng 8, năm 2018).* Cho $x, y, z$ là ba số thực phân biệt, thỏa mãn $x^3 + 1009 = 2018x$; $y^3 + 1009 = 2018y$ và $z^3 + 1009 = 2018z$. Tính giá trị của biểu thức $A = \dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}$.

**Bài 6.** *(Trích đề TS lớp 10 chuyên Toán, năm học 2020 – 2021, Sở GD&ĐT Thanh Hóa).* Cho $x, y, z$ là ba số thực thỏa mãn đồng thời các điều kiện $x + y + z = 2045$ và $(x - 18)^3 + (y - 7)^3 + (z - 2020)^3 = 0$. Tính giá trị của biểu thức
$$F = (x - 18)^{2021} + (y - 7)^{2021} + (z - 2020)^{2021}.$$

**Bài 7.** Cho các số thực $a, b, c$ thỏa mãn $5a^3 - 7a^2 + 1 = 0$, $5b^3 - 7b^2 + 1 = 0$ và $5c^3 - 7c^2 + 1 = 0$. Tính giá trị của các biểu thức:
a) $M = \dfrac{1}{a^5} + \dfrac{1}{b^5} + \dfrac{1}{c^5}$;
b) $N = \dfrac{1}{a^7} + \dfrac{1}{b^7} + \dfrac{1}{c^7}$.

**Bài 8.** Cho ba số nguyên $a, b, c$ khác $0$ nhưng có tổng bằng $0$. Chứng minh rằng:
a) $2(a^5 + b^5 + c^5)$ chia hết cho $5(a^2 + b^2 + c^2)$.
b) $4(a^7 + b^7 + c^7)$ chia hết cho $7(a^4 + b^4 + c^4)$.

**Bài 9.** Cho $x, y, z$ là các số nguyên đôi một khác nhau.
a) *(Trích đề thi HSG Toán 9, năm học 2020 – 2021, Sở GD&ĐT Đắk Lắk).* Chứng minh rằng $(x - y)^5 + (y - z)^5 + (z - x)^5$ chia hết cho $5(x - y)(y - z)(z - x)$.
b) Chứng minh rằng $(x - y)^7 + (y - z)^7 + (z - x)^7$ chia hết cho $7(x - y)(y - z)(z - x)$.
c) Chứng minh rằng $(x - y)^{11} + (y - z)^{11} + (z - x)^{11}$ chia hết cho $11(x - y)(y - z)(z - x)$.
d) Chứng minh rằng $(x - y)^{13} + (y - z)^{13} + (z - x)^{13}$ chia hết cho $13(x - y)(y - z)(z - x)$.

**Bài 10.**
a) Giải phương trình $(2x - 1)^3 + (3x - 5)^3 - (5x - 6)^3 = 0$.
b) Giải phương trình $(3x - 8)^5 + (2x - 7)^5 + (15 - 5x)^5 = 0$.
c) *(Trích đề TS lớp 10 chuyên Toán, năm học 2020 – 2021, ĐHKHTN – ĐHQG Hà Nội).* Giải phương trình $(x - 12)^7 + (2x - 12)^7 + (24 - 3x)^7 = 0$.

**Bài 11.**
a) *(Trích trong Tạp chí TH&TT số 301, tháng 07/2002).* Giải hệ phương trình
$$\begin{cases} x + y + z = 0 \\ x^2 + y^2 + z^2 = 10 \\ x^7 + y^7 + z^7 = 350. \end{cases}$$
b) Giải hệ phương trình
$$\begin{cases} x + y + z = 0 \\ x^4 + y^4 + z^4 = 18 \\ x^7 + y^7 + z^7 = 126. \end{cases}$$
c) Giải hệ phương trình
$$\begin{cases} x + y + z = 3 \\ x^2 + y^2 + z^2 = 17 \\ (x - 1)^5 + (y - 1)^5 + (z - 1)^5 = 210. \end{cases}$$

**Bài 12.** *(Trích đề thi đề nghị Olympic 30 tháng 4).* Tìm nghiệm nguyên của hệ phương trình
$$\begin{cases} 2x + y + 3z = 2 \\ (2x + 1)^3 + (y - 1)^3 = (2 - 3z)^3 - 6. \end{cases}$$

**Bài 13.** Cho các số thực $a, b, c$ thỏa mãn $\begin{cases} a + b + c = 0 \\ a^4 + b^4 + c^4 = 288. \end{cases}$ Chứng minh rằng $a^5 + b^5 + c^5 \le 960$.

**Bài 14.** Cho các số thực $a, b, c$ thỏa mãn $\begin{cases} a + b + c = 0 \\ a^4 + b^4 + c^4 = 18. \end{cases}$ Chứng minh rằng $|a^7 + b^7 + c^7| \le 126$.

**Bài 15.** Biết rằng phương trình $(x - 2)(x - 9)(x - 1945) = 2021$ có ba nghiệm là $x_1, x_2, x_3$. Tính giá trị của biểu thức
$$S = \sum_{i=1}^3 \left[(x_i - 2)^3 + (x_i - 9)^3 + (x_i - 1945)^3\right].$$
