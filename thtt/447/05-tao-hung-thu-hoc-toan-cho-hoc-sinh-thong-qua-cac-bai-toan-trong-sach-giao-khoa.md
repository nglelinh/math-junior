---
layout: thtt_article
title: "Tạo hứng thú học toán cho học sinh thông qua các bài toán trong sách giáo khoa"
slug: "05-tao-hung-thu-hoc-toan-cho-hoc-sinh-thong-qua-cac-bai-toan-trong-sach-giao-khoa"
section: "Diễn đàn dạy học toán"
author: "Lê Quang Hào (GV THPT chuyên Huỳnh Mẫn Đạt, Kiên Giang)"
issue: 447
month: "09"
year: 2014
magazine_pages: "11–12"
pages: "11–12"
lang: vi
permalink: /thtt/447/05-tao-hung-thu-hoc-toan-cho-hoc-sinh-thong-qua-cac-bai-toan-trong-sach-giao-khoa/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/447/photos/header-dien-dan.webp' | relative_url }}" alt="Diễn đàn dạy học toán">
</figure>

Trong giảng dạy, việc phát huy tính tích cực của học sinh là điều quan trọng nhất của nội dung đổi mới phương pháp. Để làm được điều này mỗi giáo viên chúng ta cần đầu tư thời gian, luôn tìm tòi và phát hiện những vấn đề mới lạ từ đó hướng học sinh đến với chân trời rộng mở của Toán học, khơi dậy lòng đam mê Toán học ở các em. Trong quá trình dạy học tôi thấy có những bài tập nhìn qua thấy rất đơn giản, nhưng nếu chúng ta chịu khó tìm hiểu thì sẽ khám phá được nhiều điều thú vị từ những bài toán đó. Trong bài viết này tôi xin trao đổi cùng đồng nghiệp về hai bài toán bất đẳng thức (BĐT) trong Sách Giáo khoa (SGK) lớp 10 chương trình Nâng cao.

## I. Hai bài toán gốc

**Bài 6** *(trang 110, SGK Toán 10 nâng cao).* *Chứng minh rằng nếu $a \ge 0$ và $b \ge 0$ thì $a^3 + b^3 \ge ab(a + b)$.*

**Lời giải.** Thật vậy, BĐT trên tương đương với

$$(a + b)(a^2 - 2ab + b^2) \ge 0 \Leftrightarrow (a + b)(a - b)^2 \ge 0$$

là BĐT đúng, đẳng thức xảy ra khi và chỉ khi $a = b$.

**Bài 7b** *(trang 110, SGK Toán 10 nâng cao).* *Chứng minh rằng với hai số thực $a, b$ tùy ý ta có $a^4 + b^4 \ge a^3 b + ab^3$.* *(Chứng minh tương tự Bài 6)*

## II. Các hướng khai thác

### 1. Hướng khai thác tổng quát hóa

Theo hướng này, ta có thể tổng quát **Bài 6** và **Bài 7b** như sau:

**Bài 6.1.** *Chứng minh rằng nếu $a \ge 0$ và $b \ge 0$ thì $a^{2n+1} + b^{2n+1} \ge a^{2n}b + ab^{2n}$ với $n$ là số nguyên dương.*

**Lời giải.** Thật vậy, BĐT trên tương đương với $(a^{2n} - b^{2n})(a - b) \ge 0$, là BĐT đúng, đẳng thức xảy ra khi và chỉ khi $a = b$.

**Bài 7.1.** *Chứng minh rằng với hai số thực $a, b$ tùy ý, ta có $a^{2n} + b^{2n} \ge a^{2n-1}b + ab^{2n-1}$ với $n$ là số nguyên dương.* *(Chứng minh tương tự Bài 6.1)*

Từ kết quả trên, tôi lưu ý học sinh khi giải một bài toán có thể chú ý đến các trường hợp riêng hoặc khả năng tổng quát hóa bài toán đó.

### 2. Hướng khai thác mức độ nâng cao

Với $a > 0, b > 0, c > 0$, từ **Bài 6** ta có

$$\frac{a^2}{b} + \frac{b^2}{a} \ge a + b, \qquad \frac{b^2}{c} + \frac{c^2}{b} \ge c + b, \qquad \frac{a^2}{c} + \frac{c^2}{a} \ge a + c.$$

Cộng theo từng vế của các BĐT này ta đề xuất được bài toán sau:

**Bài 6.2.** *Cho $a, b, c$ là ba số dương. Chứng minh rằng:*

$$\frac{a^2 + c^2}{b} + \frac{c^2 + b^2}{a} + \frac{b^2 + a^2}{c} \ge 2(a + b + c).$$

Tiếp tục biến đổi, ta có

$$\frac{a^2 + c^2}{b} + \frac{c^2 + b^2}{a} + \frac{b^2 + a^2}{c} \ge 2(a + b + c)$$

$$\Leftrightarrow a^2\left(\frac{1}{b} + \frac{1}{c}\right) + b^2\left(\frac{1}{c} + \frac{1}{a}\right) + c^2\left(\frac{1}{a} + \frac{1}{b}\right) \ge 2(a + b + c)$$

$$\Leftrightarrow a^2 \cdot \frac{b + c}{bc} + b^2 \cdot \frac{c + a}{ca} + c^2 \cdot \frac{a + b}{ab} \ge 2(a + b + c).$$

Với $a + b + c = 1$, BĐT trên tương đương với

$$a^2 \cdot \frac{1 - a}{bc} + b^2 \cdot \frac{1 - b}{ca} + c^2 \cdot \frac{1 - c}{ab} \ge 2 \Leftrightarrow a^3(1 - a) + b^3(1 - b) + c^3(1 - c) \ge 2abc.$$

Ta tiếp tục đề xuất được bài toán sau:

**Bài 6.3.** *Cho $a, b, c$ là các số dương thỏa mãn $a + b + c = 1$. Chứng minh rằng $a^3 + b^3 + c^3 \ge a^4 + b^4 + c^4 + 2abc$.*

Đặt $a = \sqrt[3]{x}, b = \sqrt[3]{y}, c = \sqrt[3]{z}$, ta lại có thêm bài toán sau:

**Bài 6.4.** *Cho $x, y, z$ là ba số dương thỏa mãn $\sqrt[3]{x} + \sqrt[3]{y} + \sqrt[3]{z} = 1$. Tìm giá trị lớn nhất của biểu thức*

$$P = \frac{x^2 - x}{\sqrt[3]{x^2} + 2\sqrt[3]{x} + \sqrt[3]{y} + \sqrt[3]{z}} + \frac{y^2 - y}{\sqrt[3]{y^2} + 2\sqrt[3]{y} + \sqrt[3]{z} + \sqrt[3]{x}} + \frac{z^2 - z}{\sqrt[3]{z^2} + 2\sqrt[3]{z} + \sqrt[3]{x} + \sqrt[3]{y}} + 2\sqrt[3]{xyz}.$$

Nếu coi $a, b, c$ là độ dài ba cạnh của một tam giác thì từ **Bài 6.2**, kết hợp với định lí sin ta có bài toán sau:

**Bài 6.5.** *Cho tam giác $ABC$. Chứng minh rằng:*

$$\frac{\sin^2 A + \sin^2 B}{\sin C} + \frac{\sin^2 B + \sin^2 C}{\sin A} + \frac{\sin^2 C + \sin^2 A}{\sin B} \ge 2(\sin A + \sin B + \sin C).$$

Đến đây, nếu áp dụng công thức $\sin^2 \alpha = 1 - \cos^2 \alpha$ thì ta lại được bài toán sau:

**Bài 6.6.** *Cho tam giác $ABC$. Chứng minh rằng:*

$$2\left(\frac{1}{\sin A} + \frac{1}{\sin B} + \frac{1}{\sin C}\right) \ge 2(\sin A + \sin B + \sin C) + \frac{\cos^2 A + \cos^2 B}{\sin C} + \frac{\cos^2 B + \cos^2 C}{\sin A} + \frac{\cos^2 C + \cos^2 A}{\sin B}.$$

Bây giờ, xuất phát từ **Bài 7.1** với $n = 1$, ta có BĐT quen thuộc $a^2 + b^2 \ge 2ab$, với mọi $a, b \in \mathbb{R}$.

- Với $n = 2$ ta có **Bài 7b**: Với mọi $a, b \in \mathbb{R}$ ta có $a^4 + b^4 \ge a^3 b + ab^3$ $(*)$. Nếu thay giả thiết bởi $a \ne 0, b \ne 0$ thì $(*) \Leftrightarrow \dfrac{a^4 + b^4}{a^2 + b^2} \ge ab$. Tương tự: $\dfrac{b^4 + c^4}{b^2 + c^2} \ge bc$, $\dfrac{c^4 + a^4}{c^2 + a^2} \ge ac$. Cộng theo từng vế các BĐT này, ta có bài toán sau:

**Bài 7.2.** *Cho $a, b, c$ là các số thực khác không. Chứng minh rằng:*

$$\frac{a^4 + b^4}{a^2 + b^2} + \frac{b^4 + c^4}{b^2 + c^2} + \frac{c^4 + a^4}{c^2 + a^2} \ge ab + bc + ca.$$

- Với $n = 3$ ta có BĐT: $a^6 + b^6 \ge a^5 b + ab^5$ $(**)$ với mọi $a, b \in \mathbb{R}$. Tương tự như trên, ta có bài toán sau:

**Bài 7.3.** *Cho $a, b, c$ là các số thực khác không. Chứng minh rằng:*

$$\frac{a^6 + b^6}{a^4 + b^4} + \frac{b^6 + c^6}{b^4 + c^4} + \frac{c^6 + a^6}{c^4 + a^4} \ge ab + bc + ca.$$

Tổng quát **Bài 7.2** và **Bài 7.3** ta được bài toán sau:

**Bài 7.4.** *Cho $a, b, c$ là các số thực khác không. Chứng minh rằng:*

$$\frac{a^{2n+2} + b^{2n+2}}{a^{2n} + b^{2n}} + \frac{b^{2n+2} + c^{2n+2}}{b^{2n} + c^{2n}} + \frac{c^{2n+2} + a^{2n+2}}{c^{2n} + a^{2n}} \ge ab + bc + ca, \quad \text{với } n \text{ nguyên dương}.$$

Việc cùng với học sinh khai thác, mở rộng, phát triển các bài toán cơ bản của SGK trong quá trình giảng dạy môn Toán trong trường THPT, đặc biệt là các lớp chuyên Toán đã thúc đẩy mạnh mẽ sự tìm tòi khám phá của các em. Rất mong các đồng nghiệp bổ sung thêm những kết quả mới, những vấn đề mới để chúng ta cùng nhau trao đổi, học hỏi.
