---
layout: thtt_article
title: "Mở rộng cho một bất đẳng thức"
slug: "06-mo-rong-cho-mot-bat-dang-thuc"
section: "Bạn đọc tìm tòi"
author: "La Đại Cương (GV THPT Cam Lộ, Quảng Trị)"
issue: 523
month: 1
year: 2021
magazine_pages: "19–20, 36"
pages: "19–20, 36"
lang: vi
permalink: /thtt/523/06-mo-rong-cho-mot-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Trong báo THTT số 514 có bài viết rất hay của thầy *Nguyễn Tuấn Anh*. Nội dung chính của bài viết đó là khai thác bất đẳng thức
$$a + b \ge \sqrt{ab} + \sqrt{\frac{a^2 + b^2}{2}} \quad \text{với } a, b \text{ không âm.}$$
Sau nhiều ngày ngắm nghía vẻ đẹp của bất đẳng thức trên thì tôi đã tìm được hướng mở rộng khá thú vị cho bất đẳng thức đó.

## 1. Mở rộng cho 3 biến (MR3)

$$a + b + c \ge \sqrt[3]{abc} + \sqrt[3]{\frac{a^2 b + b^2 c + c^2 a}{3}} + \sqrt[3]{\frac{a^2 c + c^2 b + b^2 a}{3}}$$
với $a, b, c$ không âm.

**Chứng minh.** Thật vậy, theo bất đẳng thức Holder thì ta có:
$$\text{VP} = 1 \cdot 1 \cdot \sqrt[3]{abc} + 1 \cdot 1 \cdot \sqrt[3]{\frac{a^2 b + b^2 c + c^2 a}{3}} + 1 \cdot 1 \cdot \sqrt[3]{\frac{a^2 c + c^2 b + b^2 a}{3}}$$
$$\le \sqrt[3]{1^3 + 1^3 + 1^3} \times \sqrt[3]{1^3 + 1^3 + 1^3} \times \sqrt[3]{abc + \frac{a^2 b + b^2 c + c^2 a}{3} + \frac{a^2 c + c^2 b + b^2 a}{3}}$$
$$= \sqrt[3]{9} \cdot \sqrt[3]{\frac{(a + b + c)(ab + bc + ca)}{3}} \le \sqrt[3]{9} \cdot \sqrt[3]{\frac{(a + b + c) \cdot \dfrac{(a + b + c)^2}{3}}{3}} = a + b + c = \text{VT}.$$

Dấu đẳng thức xảy ra khi $a = b = c$.

Từ đây, chúng ta có thể tạo ra nhiều bài toán bất đẳng thức và lời giải độc đáo. Chẳng hạn:

**Bài toán.** *Cho $a, b, c$ là các số thực dương. Xác định giá trị nhỏ nhất của biểu thức*
$$F = a + b + c + \frac{1}{a^2 b + b^2 c + c^2 a} + \frac{1}{a^2 c + c^2 b + b^2 a} - \sqrt[3]{abc}.$$

**Lời giải.** Theo bất đẳng thức MR3 ở trên thì ta có:
$$a + b + c \ge \sqrt[3]{abc} + \sqrt[3]{\frac{a^2 b + b^2 c + c^2 a}{3}} + \sqrt[3]{\frac{a^2 c + c^2 b + b^2 a}{3}}.$$

Vậy nên:
$$F \ge \sqrt[3]{\frac{a^2 b + b^2 c + c^2 a}{3}} + \sqrt[3]{\frac{a^2 c + c^2 b + b^2 a}{3}} + \frac{1}{a^2 b + b^2 c + c^2 a} + \frac{1}{a^2 c + c^2 b + b^2 a}.$$

Đặt $X = \sqrt[3]{\dfrac{a^2 b + b^2 c + c^2 a}{3}}$, $Y = \sqrt[3]{\dfrac{a^2 c + c^2 b + b^2 a}{3}}$. Khi đó ta có:
$$F \ge X + Y + \frac{1}{3X^3} + \frac{1}{3Y^3} = \frac{1}{3}\left(X + X + X + \frac{1}{X^3}\right) + \frac{1}{3}\left(Y + Y + Y + \frac{1}{Y^3}\right) \stackrel{\text{BĐT Cauchy}}{\ge} \frac{4}{3} + \frac{4}{3} = \frac{8}{3}.$$

Dấu đẳng thức xảy ra khi:
$$\begin{cases} a = b = c \\ X = 1/X^3 \\ Y = 1/Y^3 \end{cases} \Leftrightarrow \begin{cases} a = b = c \\ a^2 b + b^2 c + c^2 a = 3 \\ a^2 c + c^2 b + b^2 a = 3 \end{cases} \Leftrightarrow a = b = c = 1.$$

Với việc dùng bất đẳng thức Holder như trên thì chúng ta hoàn toàn có thể chứng minh được:
$$a + b + c \ge \sqrt[3]{abc} + \sqrt[3]{\frac{a^2 b + a^2 c + b^2 c}{3}} + \sqrt[3]{\frac{b^2 a + c^2 a + c^2 b}{3}}$$
hay
$$a + b + c \ge \sqrt[3]{\frac{abc + a^2 b + b^2 c}{3}} + \sqrt[3]{\frac{abc + a^2 c + c^2 b}{3}} + \sqrt[3]{\frac{abc + b^2 a + c^2 a}{3}}$$
với $a, b, c$ không âm.

## 2. Mở rộng cho $n$ biến (MRn)

*Cho $a_1, a_2, \dots, a_n$ là các số thực dương với $n \ge 2$. Đặt $X = \left\{\dfrac{a_i}{a_j} \;\middle|\; i, j \in \overline{1, n}\right\}$ và chia $X$ thành $n$ tập hợp $Y_1, Y_2, \dots, Y_n$ sao cho $|Y_i| = n$ với $i = \overline{1, n}$ và $\bigcap_{i=1}^{n} Y_i = \varnothing$ (các tập đôi một rời nhau). Gọi $S(Y_i)$ là tổng tất cả các phần tử của tập hợp $Y_i$. Chứng minh rằng:*
$$\sum_{i=1}^{n} a_i \ge \sqrt[n]{\frac{\prod_{i=1}^{n} a_i}{n}} \cdot \left(\sum_{i=1}^{n} \sqrt[n]{S(Y_i)}\right).$$

**Chứng minh.** Theo bất đẳng thức Holder ta có:
$$\sum_{i=1}^{n} \sqrt[n]{S(Y_i)} \le \left(\sqrt[n]{n}\right)^{n-1} \sqrt[n]{\sum_{i=1}^{n} S(Y_i)}.$$

Theo bất đẳng thức hợp mẫu thì ta có:
$$\sum_{i=1}^{n} S(Y_i) = \sum_{k=1}^{n} \left(\frac{\sum_{i=1}^{n} a_i}{a_k}\right) = \sum_{i=1}^{n} a_i \left(\sum_{i=1}^{n} \frac{1^2}{a_i}\right) \ge \sum_{i=1}^{n} a_i \left(\frac{n^2}{\sum_{i=1}^{n} a_i}\right) = n^2.$$
*(Ghi chú: trong quá trình chứng minh, ta cần chiều ngược lại hoặc dùng trực tiếp tổng các tích từ $\sum_{i=1}^n a_i \ge n\sqrt[n]{\prod a_i}$; bản gốc ghi $\le n^2$ và suy ra $\sum_{i=1}^n \sqrt[n]{S(Y_i)} \le (\sqrt[n]{n})^{n-1}\sqrt[n]{n^2} = n\sqrt[n]{n}$, từ đó $\sqrt[n]{\frac{\prod a_i}{n}}\left(\sum_{i=1}^n \sqrt[n]{S(Y_i)}\right) \le \sqrt[n]{\frac{\prod a_i}{n}} \cdot n\sqrt[n]{n} = n\sqrt[n]{\prod_{i=1}^n a_i} \le \sum_{i=1}^n a_i$.)*

**Minh họa 1.** *Cho $a, b, c$ là các số thực dương. Khi đó ta luôn có:*
- a) $a + b + c \ge \sqrt[3]{\dfrac{abc}{3}}\left(\sqrt[3]{3} + \sqrt[3]{\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a}} + \sqrt[3]{\dfrac{a}{c} + \dfrac{c}{b} + \dfrac{b}{a}}\right);$
- b) $a + b + c \ge \sqrt[3]{\dfrac{abc}{3}}\left(\sqrt[3]{1 + \dfrac{a}{b} + \dfrac{b}{c}} + \sqrt[3]{2 + \dfrac{c}{b}} + \sqrt[3]{\dfrac{a}{c} + \dfrac{b}{a} + \dfrac{c}{a}}\right).$

**Minh họa 2.** *Cho $a, b, c, d$ là các số thực dương. Khi đó ta luôn có:*
- a)
$$a + b + c + d \ge \sqrt[4]{\frac{abcd}{4}} \times \left(\sqrt[4]{4} + \sqrt[4]{\frac{a}{b} + \frac{b}{c} + \frac{c}{d} + \frac{d}{a}} + \sqrt[4]{\frac{a}{c} + \frac{c}{a} + \frac{b}{d} + \frac{d}{b}} + \sqrt[4]{\frac{a}{d} + \frac{d}{a} + \frac{b}{c} + \frac{c}{b}}\right);$$
- b)
$$a + b + c + d \ge \sqrt[4]{\frac{abcd}{4}} \times \left(\sqrt[4]{1 + \frac{a}{b} + \frac{a}{c} + \frac{b}{c}} + \sqrt[4]{1 + \frac{b}{a} + \frac{b}{d} + \frac{c}{d}} + \sqrt[4]{1 + \frac{c}{a} + \frac{c}{b} + \frac{d}{a}} + \sqrt[4]{1 + \frac{d}{b} + \frac{d}{c} + \frac{a}{d}}\right).$$

Như vậy là từ một bất đẳng thức đơn giản đã được mở rộng lên thành một hệ thống bất đẳng thức với tràn đầy hi vọng về những ứng dụng của sự mở rộng đó. Dưới đây là $2$ bài bất đẳng thức khó và lời giải gọn gàng (có được nhờ bất đẳng thức mở rộng) để thay cho lời kết của tác giả.

**Bài toán 1.** *Cho $a, b, c, d$ là các số thực dương. Xác định giá trị nhỏ nhất của biểu thức*
$$F = a + b + c + d + \frac{1}{\sqrt{a^2(bc + cd + db) + d^2 bc}} + \frac{1}{\sqrt{b^2(ac + cd + da) + d^2 ac}} + \frac{1}{\sqrt{c^2(ab + bd + da) + d^2 ab}} - \sqrt[4]{abcd}.$$

**Lời giải.** Theo bất đẳng thức mở rộng thì ta có:
$$a + b + c + d \ge \sqrt[4]{\frac{abcd}{4}} \times \left(\sqrt[4]{4} + \sqrt[4]{\frac{a}{b} + \frac{a}{c} + \frac{a}{d} + \frac{d}{a}} + \sqrt[4]{\frac{b}{a} + \frac{b}{c} + \frac{b}{d} + \frac{d}{b}} + \sqrt[4]{\frac{c}{a} + \frac{c}{b} + \frac{c}{d} + \frac{d}{c}}\right)$$
$$\Leftrightarrow a + b + c + d \ge \sqrt[4]{abcd} + \frac{1}{\sqrt{2}}\left(\sqrt[4]{a^2(bc + cd + db) + d^2 bc} + \sqrt[4]{b^2(ac + cd + da) + d^2 ac} + \sqrt[4]{c^2(ab + bd + da) + d^2 ab}\right).$$

Đặt
$$X = \sqrt[4]{a^2(bc + cd + db) + d^2 bc}; \quad Y = \sqrt[4]{b^2(ac + cd + da) + d^2 ac}; \quad Z = \sqrt[4]{c^2(ab + bd + da) + d^2 ab}.$$

Khi đó ta có:
$$F \ge \frac{1}{\sqrt{2}}(X + Y + Z) + \frac{1}{X^2} + \frac{1}{Y^2} + \frac{1}{Z^2}$$
$$= \left(\frac{X}{2\sqrt{2}} + \frac{X}{2\sqrt{2}} + \frac{1}{X^2}\right) + \left(\frac{Y}{2\sqrt{2}} + \frac{Y}{2\sqrt{2}} + \frac{1}{Y^2}\right) + \left(\frac{Z}{2\sqrt{2}} + \frac{Z}{2\sqrt{2}} + \frac{1}{Z^2}\right) \ge \frac{9}{2}.$$

Dấu đẳng thức xảy ra khi $a = b = c = d = 1$.

**Bài toán 2.** *Cho $a, b, c$ là các số thực dương thỏa mãn $a + b + c = 3$. Chứng minh rằng:*
$$ab + bc + ca \le \frac{3abc + 9\sqrt[3]{(abc)^2} - 27\sqrt[3]{abc} + 27}{4}.$$

**Lời giải.** Theo bất đẳng thức MR3, ta có:
$$a + b + c \ge \sqrt[3]{abc} + \sqrt[3]{\frac{a^2 b + b^2 c + c^2 a}{3}} + \sqrt[3]{\frac{a^2 c + c^2 b + b^2 a}{3}}.$$

Vì $a + b + c = 3$ nên theo bất đẳng thức Holder ta có:
$$3 - \sqrt[3]{abc} \ge \sqrt[3]{\frac{a^2 b + b^2 c + c^2 a}{3}} + \sqrt[3]{\frac{a^2 c + c^2 b + b^2 a}{3}} \ge \sqrt[3]{2^2} \cdot \sqrt[3]{\frac{ab(a + b) + bc(b + c) + ca(c + a)}{3}} = \sqrt[3]{2^2} \cdot \sqrt[3]{ab + bc + ca - abc}.$$

Từ đây ta suy ra được:
$$\left(3 - \sqrt[3]{abc}\right)^3 \ge 4(ab + bc + ca - abc) \Leftrightarrow ab + bc + ca \le \frac{3abc + 9\sqrt[3]{(abc)^2} - 27\sqrt[3]{abc} + 27}{4}.$$

## Một số bài tập đề nghị

1. Cho $a, b, c$ là các số thực dương thỏa mãn $a + b + c = 3$. Chứng minh rằng:
$$(a^2 b + b^2 c + c^2 a)(a^2 c + c^2 b + b^2 a) \le \frac{9\left(3 - \sqrt[3]{abc}\right)^6}{64}.$$
2. Cho $a$ là số thực dương. Chứng minh rằng:
$$3\sqrt{a + 1} \le \sqrt[4]{4}\left(a - \sqrt[4]{a} + 3\right).$$
3. Cho $a, b, c$ là các số thực dương thỏa mãn $abc = 1$. Chứng minh rằng:
$$\sqrt{a + 1} + \sqrt{b + 1} + \sqrt{c + 1} \le \frac{\sqrt{2}}{3}(a + b + c + 6).$$
