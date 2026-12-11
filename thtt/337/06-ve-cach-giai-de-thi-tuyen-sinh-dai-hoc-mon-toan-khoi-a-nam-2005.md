---
layout: thtt_article
title: "Về cách giải đề thi tuyển sinh đại học môn Toán khối A năm 2005"
slug: "06-ve-cach-giai-de-thi-tuyen-sinh-dai-hoc-mon-toan-khoi-a-nam-2005"
section: "Chuẩn bị thi vào Đại học"
author: "Nguyễn Anh Dũng – Đặng Thanh Hải (Hà Nội)"
issue: 337
month: "07"
year: 2005
magazine_pages: "8–10"
pages: "8–10"
lang: vi
permalink: /thtt/337/06-ve-cach-giai-de-thi-tuyen-sinh-dai-hoc-mon-toan-khoi-a-nam-2005/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/337/photos/banner-chuan-bi-dh.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị thi vào Đại học">
</figure>

**LTS.** *Kì thi tuyển sinh vào Đại học Khối A năm nay diễn ra vào hai ngày 4, 5/7/2005. Đề thi môn Toán khối A năm nay được đánh giá là khá cơ bản, phù hợp với chương trình và có tính phân loại học sinh. Tòa soạn nhận được lời giải và các bình luận của các thầy giáo về đề thi này. Dưới đây xin giới thiệu đáp án và lời bình của các thầy giáo Nguyễn Anh Dũng và Đặng Thanh Hải cho hai câu IV, V. Đáp án và lời bình cho các câu còn lại chúng tôi sẽ đăng ở số báo tiếp theo.*

### Câu IV. 1)

*Tính tích phân*

$$I = \int_0^{\frac{\pi}{2}} \frac{\sin 2x + \sin x}{\sqrt{1 + 3\cos x}}\,dx.$$

**Lời giải.**

Ta có $\sin 2x + \sin x = (2\cos x + 1)\sin x$.

Đặt $t = \sqrt{1 + 3\cos x}$ $(1)$.

Ta được:

$$dt = \frac{-3\sin x}{2\sqrt{1 + 3\cos x}}\,dx \Rightarrow \frac{\sin x}{\sqrt{1 + 3\cos x}}\,dx = -\frac{2dt}{3}. \qquad (2)$$

Từ $(1)$ có $\cos x = \dfrac{t^2 - 1}{3} \Rightarrow 2\cos x + 1 = \dfrac{2t^2 + 1}{3}$ $(3)$.

Đổi cận: $x = 0 \Rightarrow t = 2$; $x = \dfrac{\pi}{2} \Rightarrow t = 1$.

Từ $(2)$, $(3)$ có:

$$I = \int_1^2 \left(\frac{4t^2}{9} + \frac{2}{9}\right)dt = \left.\left(\frac{4t^3}{27} + \frac{2t}{9}\right)\right|_1^2 = \frac{34}{27}.$$

**Lưu ý.**
1. Cũng có thể đặt $\cos x = t$, sau đó tính tích phân đối với hàm biến $t$.
2. Để tính tích phân dạng $\displaystyle\int \frac{a\sin 2x + b\sin x}{\sqrt{c + d\cos x}}\,dx$, ta đổi biến số bằng cách đặt $t = \sqrt{c + d\cos x}$.

**Bài luyện tập.** Tính tích phân

$$I = \int_0^{\frac{\pi}{3}} \frac{2\sin 2x + 3\sin x}{\sqrt{6\cos x - 2}}\,dx.$$

### Câu IV. 2)

*Tìm số nguyên dương $n$ sao cho*

$$C_{2n+1}^1 - 2\cdot 2C_{2n+1}^2 + 3\cdot 2^2 C_{2n+1}^3 - 4\cdot 2^3 C_{2n+1}^4 + \dots + (2n + 1)\cdot 2^{2n} C_{2n+1}^{2n+1} = 2005$$

*($C_n^k$ là tổ hợp chập $k$ của $n$ phần tử).*

**Lời giải.**

Xét đa thức $P(x) = (x + 1)^{2n+1}$:

$$P(x) = C_{2n+1}^0 + C_{2n+1}^1 x + C_{2n+1}^2 x^2 + C_{2n+1}^3 x^3 + \dots + C_{2n+1}^{2n+1} x^{2n+1}$$

$$P'(x) = C_{2n+1}^1 + 2C_{2n+1}^2 x + 3C_{2n+1}^3 x^2 + \dots + (2n + 1)C_{2n+1}^{2n+1} x^{2n}.$$

Thay $x = -2$:

$$P'(-2) = C_{2n+1}^1 - 2\cdot 2C_{2n+1}^2 + 3\cdot 2^2 C_{2n+1}^3 - \dots + (2n + 1)\cdot 2^{2n} C_{2n+1}^{2n+1} = 2005.$$

Mặt khác, $P(x) = (x + 1)^{2n+1} \Rightarrow P'(x) = (2n + 1)(x + 1)^{2n}$, nên

$$P'(-2) = 2n + 1 = 2005 \Rightarrow n = 1002.$$

**Lưu ý.**
1. Để tính tổng dạng $S = C_n^1 + 2aC_n^2 + 3a^2C_n^3 + \dots + na^{n-1}C_n^n$, ta xét đa thức $P(x) = (x + 1)^n$, rồi khai triển nhị thức Newton, ta được $S = P'(a)$.
2. Để tính tổng dạng

$$S = \frac{a - b}{1}C_n^0 + \frac{a^2 - b^2}{2}C_n^1 + \frac{a^3 - b^3}{3}C_n^2 + \dots + \frac{a^{n+1} - b^{n+1}}{n + 1}C_n^n,$$

ta xét đa thức $P(x) = (x + 1)^n$, rồi khai triển nhị thức Newton, ta được $S = \displaystyle\int_b^a P(x)\,dx$.

**Bài luyện tập.** Tính tổng:
a) $S = C_n^0 - 2C_n^1 + 3C_n^2 - 4C_n^3 + \dots + (-1)^n(n + 1)C_n^n$.
b) $S = C_n^0 + \dfrac{1}{2}C_n^1 + \dfrac{1}{3}C_n^2 + \dots + \dfrac{1}{n + 1}C_n^n$.

### Câu V

*Cho $x, y, z$ là các số dương thỏa mãn $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 4$. Chứng minh rằng*

$$\frac{1}{2x + y + z} + \frac{1}{x + 2y + z} + \frac{1}{x + y + 2z} \le 1.$$

**Lời giải.**

**Cách 1.** Áp dụng BĐT $\dfrac{1}{x} + \dfrac{1}{y} \ge \dfrac{4}{x + y}$ với $x, y > 0$, ta được:

$$8 = 2\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) = \left(\frac{1}{x} + \frac{1}{y}\right) + \left(\frac{1}{y} + \frac{1}{z}\right) + \left(\frac{1}{z} + \frac{1}{x}\right) \ge 4\left(\frac{1}{x + y} + \frac{1}{y + z} + \frac{1}{z + x}\right). \qquad (1)$$

Tương tự, ta có:

$$2\left(\frac{1}{x + y} + \frac{1}{y + z} + \frac{1}{z + x}\right) = \left(\frac{1}{x + y} + \frac{1}{x + z}\right) + \left(\frac{1}{x + y} + \frac{1}{y + z}\right) + \left(\frac{1}{y + z} + \frac{1}{z + x}\right)$$

$$\ge 4\left(\frac{1}{2x + y + z} + \frac{1}{x + 2y + z} + \frac{1}{x + y + 2z}\right). \qquad (2)$$

Từ $(1)$, $(2)$ suy ra

$$8 \ge 8\left(\frac{1}{2x + y + z} + \frac{1}{x + 2y + z} + \frac{1}{x + y + 2z}\right) \Rightarrow \text{đpcm}.$$

Đẳng thức xảy ra khi $x = y = z = \dfrac{3}{4}$.

**Cách 2.** Áp dụng BĐT $\dfrac{1}{x} + \dfrac{1}{y} \ge \dfrac{4}{x + y}$ và BĐT Cô-si cho các số dương ta có:

$$2x + y + z = (x + y) + (x + z) \ge 2\left(\sqrt{xy} + \sqrt{xz}\right).$$

Do đó:

$$\frac{1}{2x + y + z} \le \frac{1}{2}\left(\frac{1}{\sqrt{xy} + \sqrt{xz}}\right) \le \frac{1}{8}\left(\frac{1}{\sqrt{xy}} + \frac{1}{\sqrt{xz}}\right).$$

Tương tự:

$$\frac{1}{x + 2y + z} \le \frac{1}{8}\left(\frac{1}{\sqrt{xy}} + \frac{1}{\sqrt{yz}}\right), \qquad \frac{1}{x + y + 2z} \le \frac{1}{8}\left(\frac{1}{\sqrt{xz}} + \frac{1}{\sqrt{yz}}\right).$$

Cộng theo từng vế 3 BĐT trên ta được:

$$\frac{1}{2x + y + z} + \frac{1}{x + 2y + z} + \frac{1}{x + y + 2z} \le \frac{1}{4}\left(\frac{1}{\sqrt{xy}} + \frac{1}{\sqrt{yz}} + \frac{1}{\sqrt{zx}}\right). \qquad (3)$$

Mặt khác từ BĐT Cô-si:

$$4 = \frac{1}{2}\left(\frac{1}{x} + \frac{1}{y}\right) + \frac{1}{2}\left(\frac{1}{y} + \frac{1}{z}\right) + \frac{1}{2}\left(\frac{1}{z} + \frac{1}{x}\right) \ge \frac{1}{\sqrt{xy}} + \frac{1}{\sqrt{yz}} + \frac{1}{\sqrt{zx}}. \qquad (4)$$

Từ $(3)$, $(4)$ suy ra

$$\frac{1}{2x + y + z} + \frac{1}{x + 2y + z} + \frac{1}{x + y + 2z} \le 1.$$

**Cách 3.** Áp dụng BĐT Cô-si cho 4 số dương (hoặc BĐT Bu-nhi-a-cốp-xki):

$$(x + x + y + z)\left(\frac{1}{x} + \frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) \ge 4\sqrt[4]{x^2yz}\cdot 4\sqrt[4]{\frac{1}{x^2yz}} = 16.$$

Suy ra

$$\frac{1}{2x + y + z} \le \frac{1}{16}\left(\frac{2}{x} + \frac{1}{y} + \frac{1}{z}\right).$$

Tương tự

$$\frac{1}{x + 2y + z} \le \frac{1}{16}\left(\frac{1}{x} + \frac{2}{y} + \frac{1}{z}\right), \qquad \frac{1}{x + y + 2z} \le \frac{1}{16}\left(\frac{1}{x} + \frac{1}{y} + \frac{2}{z}\right).$$

*(Tiếp trang 10)* Cộng theo từng vế ba BĐT trên ta được:

$$\frac{1}{2x + y + z} + \frac{1}{x + 2y + z} + \frac{1}{x + y + 2z} \le \frac{1}{4}\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) = 1.$$

**Lưu ý.** Bạn đọc có thể xem thêm một số cách giải cho BĐT tương tự, đó là câu III (Đề thi Tuyển sinh lớp 10 CT ĐH Vinh năm 2002) THTT số 309, tháng 3.2003.

**Bài luyện tập.** Cho $a_1, a_2, \dots, a_n$ là các số dương thỏa mãn điều kiện $\dfrac{1}{a_1} + \dfrac{1}{a_2} + \dots + \dfrac{1}{a_n} = k$ với $n > 1$ và $k > 0$ cho trước. Chứng minh rằng:

$$\frac{1}{(n - 1)a_1 + a_2 + \dots + a_n} + \frac{1}{a_1 + (n - 1)a_2 + a_3 + \dots + a_n} + \dots + \frac{1}{a_1 + \dots + a_{n-1} + (n - 1)a_n} \le \frac{k}{2(n - 1)}.$$
