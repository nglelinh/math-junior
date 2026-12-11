---
layout: thtt_article
title: "Vận dụng một số tính chất đơn điệu của hàm số để giải toán"
slug: "05-van-dung-mot-so-tinh-chat-don-dieu-cua-ham-so-de-giai-toan"
section: "Chuẩn bị thi vào Đại học"
author: "Trịnh Tuân (GV Khoa CNTT ĐH Thủy Lợi, Hà Nội)"
issue: 359
month: "05"
year: 2007
magazine_pages: "6–7"
pages: "6–7"
lang: vi
permalink: /thtt/359/05-van-dung-mot-so-tinh-chat-don-dieu-cua-ham-so-de-giai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/359/photos/banner-dai-hoc.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị thi vào Đại học">
</figure>

> *Tính chất của các hàm số được xem như một trong những công cụ rất "lợi hại" để giải các phương trình, bất phương trình và nó cũng đã được nhiều tác giả đề cập trong các tài liệu tham khảo. Ở bài viết này chúng tôi muốn phân tích kĩ hơn về việc vận dụng sáng tạo các tính chất đơn điệu của hàm số để giải quyết lớp các bài toán về phương trình, bất phương trình vô tỉ. Đó là các tính chất sau đây.*

- **Tính chất 1.** Giả sử hàm số $f(x)$ đơn điệu trên tập $\mathscr{D} \subset \mathbb{R}$ với $x_1, x_2 \in \mathscr{D}$, khi đó ta có $f(x_1) = f(x_2) \Leftrightarrow x_1 = x_2$.
- **Tính chất 2.** Nếu hàm số $f(x)$ đơn điệu và liên tục trên khoảng $(a; b)$ thì tồn tại nhiều nhất một điểm $x_0 \in (a; b)$ để $f(x_0) = 0$.
- **Tính chất 3 (Định lí Bolzano–Cauchy).** Nếu hàm số $f(x)$ liên tục trên đoạn $[a; b]$ và $f(a) \cdot f(b) < 0$ thì tồn tại ít nhất một điểm $x_0 \in (a; b)$ để $f(x_0) = 0$.
- **Tính chất 4.** Nếu hàm số $f(x)$ đơn điệu và liên tục trên đoạn $[a; b]$ và $f(a) \cdot f(b) < 0$ thì tồn tại duy nhất một điểm $x_0 \in (a; b)$ để $f(x_0) = 0$.

Rõ ràng các tính chất 2, 3 và 4 đã cho chúng ta thấy số nghiệm của phương trình $f(x) = 0$ trên $(a; b)$. Các tính chất trên các bạn có thể tìm được ở rất nhiều các tài liệu khác nhau. Việc sử dụng nó vào lớp các bài toán về phương trình, bất phương trình vô tỉ sau đây sẽ cho ta những lời giải "đẹp".

### Bài toán 1

*Giải phương trình*

$$(2x + 1)\left(2 + \sqrt{4x^2 + 4x + 4}\right) + 3x\left(2 + \sqrt{9x^2 + 3}\right) = 0 \qquad (1).$$

**Lời giải.** Chuyển phương trình (1) về dạng:

$$(2x + 1)\left[2 + \sqrt{(2x + 1)^2 + 3}\right] = (-3x)\left[2 + \sqrt{(-3x)^2 + 3}\right]$$

và như vậy (1) chính là phương trình $f(2x + 1) = f(-3x)$, trong đó $f(t) = t\left(2 + \sqrt{t^2 + 3}\right)$, $t \in \mathbb{R}$. Ta có $f(t)$ là hàm đồng biến và liên tục trên $\mathbb{R}$, và nhờ tính chất 1 chúng ta có $2x + 1 = -3x$. Lúc đó $x = -\dfrac{1}{5}$ là nghiệm của phương trình (1). $\square$

### Bài toán 2

*Tìm tập giá trị của hàm số*

$$f(x) = \sqrt{x^2 + x + 1} + \sqrt{x^2 - x + 1}.$$

**Lời giải.** Ta có:

$$f'(x) = \frac{x + \dfrac{1}{2}}{\sqrt{\left(x + \dfrac{1}{2}\right)^2 + \dfrac{3}{4}}} - \frac{\dfrac{1}{2} - x}{\sqrt{\left(\dfrac{1}{2} - x\right)^2 + \dfrac{3}{4}}} = h\left(x + \frac{1}{2}\right) - h\left(\frac{1}{2} - x\right) \qquad (2),$$

ở đó $h(t) = \dfrac{t}{\sqrt{t^2 + \dfrac{3}{4}}}$, với $t \in \mathbb{R}$. Ta thấy hàm số $h(t)$ đồng biến trên $\mathbb{R}$. Từ (2) ta có:

$$f'(x) > 0 \Leftrightarrow h\left(x + \frac{1}{2}\right) > h\left(\frac{1}{2} - x\right) \Leftrightarrow x + \frac{1}{2} > \frac{1}{2} - x \Leftrightarrow x \in (0; +\infty).$$

Ngược lại $f'(x) < 0 \Leftrightarrow x \in (-\infty; 0)$ và $f'(x) = 0 \Leftrightarrow x = 0$.

Mặt khác $f(0) = 2$ và $\lim\limits_{x \to \pm\infty} f(x) = +\infty$. Nên tập giá trị của hàm số là $[2; +\infty)$. $\square$

### Bài toán 3

*Giải bất phương trình*

$$\sqrt{7x + 7} + \sqrt{7x - 6} + 2\sqrt{49x^2 + 7x - 42} < 181 - 14x \qquad (3).$$

*(Đề thi Học viện An ninh KA2001)*

**Lời giải.** Bất phương trình (3) được viết lại dưới dạng:

$$\left(\sqrt{7x + 7} + \sqrt{7x - 6}\right)^2 + \left(\sqrt{7x + 7} + \sqrt{7x - 6}\right) - 182 < 0 \Leftrightarrow \sqrt{7x + 7} + \sqrt{7x - 6} - 13 < 0 \qquad (4).$$

Nhận thấy hàm số $f(x) = \sqrt{7x + 7} + \sqrt{7x - 6} - 13$ đồng biến trên $\left[\dfrac{6}{7}; +\infty\right)$. Mặt khác $f(6) = 0$.

Nhờ tính chất 2 thấy rằng $x_0 = 6 \in \left[\dfrac{6}{7}; +\infty\right)$ là nghiệm duy nhất của phương trình $f(x) = 0$ trên $\left[\dfrac{6}{7}; +\infty\right)$. *Đáp số:* $x \in \left[\dfrac{6}{7}; 6\right)$. $\square$

### Bài toán 4

*Cho các số dương $c_1, c_2, c_3$ thỏa mãn $c_1 > c_2 > c_3$. Chứng minh rằng phương trình $\sqrt{x - c_1} + \sqrt{x - c_2} = \sqrt{x - c_3}$ có nghiệm duy nhất.*

**Lời giải.** Phương trình trên được đưa về dạng:

$$\sqrt{\frac{x - c_1}{x - c_3}} + \sqrt{\frac{x - c_2}{x - c_3}} - 1 = 0, \qquad \text{với ĐK } x \in [c_1; +\infty).$$

Xét hàm số $f(x) = \sqrt{\dfrac{x - c_1}{x - c_3}} + \sqrt{\dfrac{x - c_2}{x - c_3}} - 1$ với $x \in [c_1; +\infty)$. Khi đó:

$$f'(x) = \frac{c_1 - c_3}{2(x - c_3)^2\sqrt{\dfrac{x - c_1}{x - c_3}}} + \frac{c_2 - c_3}{2(x - c_3)^2\sqrt{\dfrac{x - c_2}{x - c_3}}} > 0.$$

Do giả thiết $c_1 > c_2 > c_3$ nên hàm số $f(x)$ đồng biến trên $[c_1; +\infty)$. Mặt khác $f(c_1) = \sqrt{\dfrac{c_1 - c_2}{c_1 - c_3}} - 1 < 0$ và $\lim\limits_{x \to +\infty} f(x) = 1$.

Sử dụng tính chất 3 ta thấy phương trình $f(x) = 0$ có duy nhất nghiệm $x_0 \in (c_1; +\infty)$. $\square$

### Bài toán 5

*Cho $c_1 > c_2 > c_3 > 0$. Tìm giá trị nhỏ nhất của hàm số*

$$f(x) = \sqrt{\frac{x - c_1}{x - c_3}} + \sqrt{\frac{x - c_2}{x - c_3}} - 1.$$

**Hướng dẫn giải.** Ở đây để nhận được kết quả cho bài toán này các bạn cần lưu ý: $f(x)$ đồng biến trên $(-\infty; c_3) \cup [c_1; +\infty)$ và $\lim\limits_{x \to \pm\infty} f(x) = 1$; $\lim\limits_{x \to c_3^-} f(x) = +\infty$.

Khi đó $\min f(x) = f(c_1) = \sqrt{\dfrac{c_1 - c_2}{c_1 - c_3}} - 1 < 0$.

Một điều thú vị nữa là khi thay $c_1 = \sin A$, $c_2 = \sin B$ và $c_3 = \sin C$ trong đó $A, B, C$ là các góc của một tam giác nhọn với giả thiết $A > B > C$ thì các bài toán 4 và 5 là đề thi tuyển sinh vào trường ĐH Bách khoa Hà Nội 1998.

### Bài tập tự luyện

**Bài 1.** Giải các phương trình sau:
a) $\sqrt{x} + \sqrt{x - 5} + \sqrt{x + 7} + \sqrt{x + 16} = 14$;
b) $\sqrt{x + \sqrt{x^2 - x + 1}} - \sqrt{x + 1 + \sqrt{x^2 + x + 1}} = 1$.

**Bài 2.** Giải các bất phương trình sau:
a) $\sqrt{x + 5} + \sqrt{2x + 3} \le 9$;
b) $\sqrt{x^2 - 2x + 3} - \sqrt{x^2 - 6x + 11} > \sqrt{3 - x} - \sqrt{x - 1}$.

**Bài 3.** Tìm tập giá trị của hàm số $y = \sqrt{x^2 + 2x + 4} - \sqrt{x^2 - 2x + 4}$. *(Đề thi Học viện An ninh Khối A 1997)*

**Bài 4.** Chứng tỏ rằng phương trình $\sqrt{x + 1} + \sqrt[3]{x + 27} = 3\sqrt[3]{16 - x}$ có nghiệm trên $[0; 8]$.

**Bài 5.** Cho tam giác $ABC$ nhọn, $A > B > C$.
a) Tìm giá trị nhỏ nhất của hàm số $y = \sqrt{\dfrac{x - \sin A}{x - \sin C}} + \sqrt{\dfrac{x - \sin B}{x - \sin C}} - 1$.
b) Chứng minh rằng phương trình $\sqrt{x - \sin A} + \sqrt{x - \sin B} = \sqrt{x - \sin C}$ có nghiệm duy nhất. *(Đề thi ĐH Bách khoa Hà Nội 1999)*

**Bài 6.** Biện luận theo $a$ số nghiệm của phương trình $\sqrt{2 - x^2}\cdot \sin x + \sqrt{2 + x^2}\cdot \cos x = |a + 1| + |a - 1|$. *(Đề thi ĐH Bách khoa Hà Nội 1999)*

*Chúc các bạn thành công trong kì thi Đại học sắp tới.*
