---
layout: thtt_article
title: "Từ một bài toán quen thuộc về bất đẳng thức"
slug: "01-tu-mot-bai-toan-quen-thuoc-ve-bat-dang-thuc"
section: "Dành cho các bạn Trung học cơ sở"
author: "Nguyễn Để (Sở Giáo dục và Đào tạo Hải Phòng)"
issue: 248
month: "02"
year: 1998
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/248/01-tu-mot-bai-toan-quen-thuoc-ve-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/248/photos/danh-cho-thcs.webp' | relative_url }}" alt="Dành cho các bạn Trung học cơ sở">
</figure>

*Bài viết này chúng tôi muốn đề cập đến một bất đẳng thức quen thuộc làm cầu nối cho việc chứng minh các bất đẳng thức khác phức tạp hơn. Đó chính là Bất đẳng thức Na-sơ-bít (Nesbitt):*

Với $a, b, c$ là các số dương thì:
$$\frac{a}{b+c} + \frac{b}{a+c} + \frac{c}{a+b} \ge \frac{3}{2} \qquad (*)$$
*(xem thêm Tạp chí TH &amp; TT số 66 và số 106).*

**Giải.** Ta kí hiệu vế trái của $(*)$ là $A$ và biến đổi như sau:
$$A + 3 = (a + b + c)\left(\frac{1}{a+b} + \frac{1}{a+c} + \frac{1}{b+c}\right).$$

Đặt $u = a + b$, $v = a + c$, $t = b + c$, ta có:
$$A + 3 = \frac{1}{2}(u + v + t)\left(\frac{1}{u} + \frac{1}{v} + \frac{1}{t}\right).$$

Ta có:
$$B = (u + v + t)\left(\frac{1}{u} + \frac{1}{v} + \frac{1}{t}\right) = 3 + \left(\frac{v}{u} + \frac{u}{v}\right) + \left(\frac{t}{u} + \frac{u}{t}\right) + \left(\frac{t}{v} + \frac{v}{t}\right).$$

Áp dụng bất đẳng thức Côsi ta được $B \ge 9$. Từ đó suy ra $A \ge \dfrac{3}{2}$.

Dễ thấy đẳng thức xảy ra khi và chỉ khi $a = b = c$.

Ta hãy tìm cách khai thác bài toán trên. Để ý thấy rằng nếu ta nhân cả hai vế của $(*)$ với $a + b + c$ ta có bất đẳng thức:
$$(a + b + c)\left(\frac{a}{b+c} + \frac{b}{a+c} + \frac{c}{a+b}\right) \ge \frac{3}{2}(a + b + c)$$
$$\Leftrightarrow \frac{a^2}{b+c} + \frac{b^2}{a+c} + \frac{c^2}{a+b} \ge \frac{a + b + c}{2}.$$

Kết quả trên dẫn đến các phép biến đổi bài toán sau:

## Bài toán 1
Giả sử $a, b, c$ là các số dương. Chứng minh rằng:
$$\frac{a^2}{b+c} + \frac{b^2}{a+c} + \frac{c^2}{a+b} \ge \frac{a + b + c}{2}. \qquad (1)$$

Ta thấy rằng từ vế phải của $(1)$ nếu thêm điều kiện $abc = 1$ thì theo bất đẳng thức Côsi ta có:
$$a + b + c \ge 3\sqrt[3]{abc} = 3.$$

Khi đó vế phải của $(1)$ biến đổi và từ tính chất bắc cầu của bất đẳng thức ta có bài toán 2:

## Bài toán 2
Giả sử $a, b, c$ là các số dương thỏa mãn điều kiện $abc = 1$. Chứng minh rằng:
$$\frac{a^2}{b+c} + \frac{b^2}{a+c} + \frac{c^2}{a+b} \ge \frac{3}{2}. \qquad (2)$$

Như vậy muốn chứng minh bất đẳng thức $(2)$ ta phải xuất phát từ bất đẳng thức $(*)$, sau đó thực hiện hai bước sau ta sẽ có khẳng định:
- **Bước 1:** Nhân 2 vế của $(*)$ với $a + b + c$ và biến đổi.
- **Bước 2:** Chứng minh bất đẳng thức $\dfrac{a+b+c}{2} \ge \dfrac{3}{2}$.

Đến đây, nếu từ $(2)$ và từ giả thiết ta biến đổi theo các bước:
- **Bước 1:** Bình phương hai vế của $(2)$.
- **Bước 2:** Nhân 2 vế của bất đẳng thức thu được sau bước 1 với $\dfrac{1}{2}$.
- **Bước 3:** Thay thế các biểu thức $a^2b^2,\; a^2c^2,\; b^2c^2$ bằng các biểu thức tương ứng $\dfrac{1}{c^2},\; \dfrac{1}{b^2},\; \dfrac{1}{a^2}$.

Từ ba bước biến đổi trên dẫn đến bài toán 3:

## Bài toán 3
Giả sử $a, b, c$ là các số dương thỏa mãn điều kiện $abc = 1$. Chứng minh rằng:
$$\frac{a^4}{2(b+c)^2} + \frac{b^4}{2(a+c)^2} + \frac{c^4}{2(a+b)^2} + \frac{1}{c^2(a+c)(b+c)} + \frac{1}{b^2(a+b)(b+c)} + \frac{1}{a^2(a+c)(a+b)} \ge \frac{9}{8}.$$

*(Ghi chú biên tập: bản in gốc in nhầm vế phải là $\dfrac{1}{8}$ và dấu $=$ thay vì $+$ giữa hai phân thức; thực tế từ $\dfrac{1}{2}\left(\dfrac{3}{2}\right)^2 = \dfrac{9}{8}$.)*

Bây giờ ta xét tiếp:

## Bài toán 4
Giả sử $a, b, c$ là các số dương thỏa mãn điều kiện $abc = 1$. Chứng minh rằng:
$$\frac{2}{a^3(b+c)} + \frac{2}{b^3(a+c)} + \frac{2}{c^3(a+b)} \ge 3. \qquad (4)$$

Dễ thấy bất đẳng thức cần chứng minh tương đương với bất đẳng thức:
$$\frac{1}{a^3(b+c)} + \frac{1}{b^3(a+c)} + \frac{1}{c^3(a+b)} \ge \frac{3}{2}.$$

Để chứng minh $(4)$ ta đặt:
$$x = \frac{1}{a},\quad y = \frac{1}{b},\quad z = \frac{1}{c}.$$

Khi đó bất đẳng thức $(4)$ có dạng:
$$\frac{x^2}{y+z} + \frac{y^2}{x+z} + \frac{z^2}{x+y} \ge \frac{3}{2}.$$

Bất đẳng thức trên chính là bất đẳng thức $(2)$.

Con đường đi từ $(*)$ đến $(1)$, $(2)$, $(3)$, $(4)$ phải chăng là con đường sáng tạo ra các bất đẳng thức mới từ một bất đẳng thức đã biết.
