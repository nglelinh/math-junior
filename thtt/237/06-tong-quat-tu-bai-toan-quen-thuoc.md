---
layout: thtt_article
title: "Tổng quát từ bài toán quen thuộc"
slug: "06-tong-quat-tu-bai-toan-quen-thuoc"
section: "Dành cho các bạn chuẩn bị thi vào Đại học"
author: "Trịnh Tuân (Thanh Hóa)"
issue: 237
month: "03"
year: 1997
magazine_pages: "12"
pages: "12"
lang: vi
permalink: /thtt/237/06-tong-quat-tu-bai-toan-quen-thuoc/
---

Bất đẳng thức lượng giác trong tam giác là một chủ đề hấp dẫn và lí thú. Nhưng đây cũng là nỗi lo cho rất nhiều bạn hằng năm khi bước vào các kì thi đại học. Trong bài viết ngắn này, chúng ta cùng tìm hiểu thêm về một số bất đẳng thức hàm tang và hàm cotang.

### Bài toán 1

**(1-a)** Cho $\triangle ABC$ nhọn thì:
$$\tan A + \tan B + \tan C \ge 3\sqrt{3}$$
*(Bộ đề thi ĐH số 88 $\mathrm{II}_2$)*

**(1-b)** Cho $\triangle ABC$ thì:
$$\tan \frac{A}{2} + \tan \frac{B}{2} + \tan \frac{C}{2} \ge \sqrt{3}.$$

Giải quyết (1-a) thì không có gì đáng bàn nhưng từ (1-a) cho ta:
$$\tan A \cdot \tan B \cdot \tan C \ge 3\sqrt{3} \tag{2-a}$$
và từ đó ta được $\min(\tan A \tan B \tan C) = 3\sqrt{3} \Leftrightarrow \triangle ABC$ đều *(Đề thi số 10 $\mathrm{II}_1$ – Bộ đề thi)*.

Từ (2-a) và bất đẳng thức Côsi cho ta:
$$\tan^2 A + \tan^2 B + \tan^2 C \ge 3\sqrt[3]{(3\sqrt{3})^2} = 9. \tag{3-a}$$

Tổng quát hóa bài toán: Cho $\triangle ABC$ nhọn, $n \in \mathbb{N}^*$ thì ta có:
$$\tan^n A + \tan^n B + \tan^n C \ge 3\sqrt[3]{(3\sqrt{3})^n}. \tag{4-a}$$
Nhờ (2-a) và bất đẳng thức Côsi ta được (4-a).

Đặc biệt với $n = 6$ ta có:
$$\tan^6 A + \tan^6 B + \tan^6 C \ge 81$$
*(Đề ĐH Thương mại 1996)*.

Nếu ta đặt $-p = \tan A + \tan B + \tan C \Rightarrow p \le -3\sqrt{3}$,
$$q = \tan A \tan B + \tan A \tan C + \tan B \tan C \ge 3\sqrt[3]{(\tan A \tan B \tan C)^2} \ge 9$$
thì ta nhận được bài toán:

> Giả sử $\triangle ABC$ nhọn, $\tan A, \tan B, \tan C$ là 3 nghiệm của phương trình
> $$x^3 + px^2 + qx + p = 0, \quad q \neq 1$$
> thì $p \le -3\sqrt{3}$, $q > 1$. *(Đề thi HSG PTTH toàn quốc 1988)*

Từ bài toán (1-b) ta thấy có rất nhiều cách chứng minh.

Bình phương 2 vế của (1-b) thì được bất đẳng thức đúng:
$$\tan^2 \frac{A}{2} + \tan^2 \frac{B}{2} + \tan^2 \frac{C}{2} \ge \tan \frac{A}{2}\tan \frac{B}{2} + \tan \frac{A}{2}\tan \frac{C}{2} + \tan \frac{B}{2}\tan \frac{C}{2}$$
và như vậy ta nhận được:
$$\tan^2 \frac{A}{2} + \tan^2 \frac{B}{2} + \tan^2 \frac{C}{2} \ge 1. \tag{2-b}$$

Lẽ đương nhiên chúng ta còn nhận được từ đẳng thức:
$$\tan \frac{A}{2}\tan \frac{B}{2} + \tan \frac{A}{2}\tan \frac{C}{2} + \tan \frac{B}{2}\tan \frac{C}{2} = 1 \Rightarrow \tan \frac{A}{2}\tan \frac{B}{2}\tan \frac{C}{2} \le \frac{1}{3\sqrt{3}}. \tag{3-b}$$

Nhờ bất đẳng thức (2-b) và bất đẳng thức Côsi suy rộng ta sẽ có bài toán tổng quát:

Cho $\triangle ABC$, $n \in \mathbb{N}^*$ thì:
$$\tan^{2n}\frac{A}{2} + \tan^{2n}\frac{B}{2} + \tan^{2n}\frac{C}{2} \ge \frac{1}{3^{n-1}}. \tag{4-b}$$
Dấu "$=$" xảy ra khi $\triangle ABC$ đều.

Thật vậy:
$$\left(\tan^2 \frac{A}{2}\right)^n + \left(\tan^2 \frac{B}{2}\right)^n + \left(\tan^2 \frac{C}{2}\right)^n \ge 3\left(\frac{\tan^2 \frac{A}{2} + \tan^2 \frac{B}{2} + \tan^2 \frac{C}{2}}{3}\right)^n \ge 3 \cdot \frac{1}{3^n} = \frac{1}{3^{n-1}}.$$

Chú ý rằng khi $n = 3$ thì ta được:
$$\tan^6 \frac{A}{2} + \tan^6 \frac{B}{2} + \tan^6 \frac{C}{2} \ge \frac{1}{9}.$$
Dấu "$=$" xảy ra khi $\triangle ABC$ đều *(Đề thi ĐH Giao thông Vận tải 1996)*.

Nếu biết kết hợp các bất đẳng thức này lại ta sẽ được các bài khá đẹp, chẳng hạn nhờ (2-b), (3-b):

> Cho $\triangle ABC$, nếu $\left(\tan^2 \frac{A}{2} + \tan^2 \frac{B}{2} + \tan^2 \frac{C}{2}\right) - \left(\tan \frac{A}{2}\tan \frac{B}{2}\tan \frac{C}{2}\right)^2 = \dfrac{26}{27}$ thì $\triangle ABC$ đều.

Chắc rằng đến đây các bạn sẽ nghĩ đến việc tổng quát bài toán này. Hoàn toàn tương tự cho bài toán mở rộng của hàm cotang:

### Bài toán 2

Cho $\triangle ABC$:
- **(2-c)** $\cot A + \cot B + \cot C \ge \sqrt{3}$
- **(2-d)** $\cot \dfrac{A}{2} + \cot \dfrac{B}{2} + \cot \dfrac{C}{2} \ge 3\sqrt{3}$.

Các bạn sẽ nhận được các bất đẳng thức đẹp như hàm tang. Xin chúc các bạn thành công trong kì thi vào đại học sắp tới.

### Bài tập tự luyện

Các bạn hãy luyện qua ba bài toán sau:

1. Cho $\triangle ABC$ nhọn. Chứng minh:
   $$(\tan A)^{\tan A} \times (\tan B)^{\tan B} \times (\tan C)^{\tan C} \ge (\sqrt{3})^{3\sqrt{3}}.$$
2. Cho $\triangle ABC$ nhọn. Chứng minh:
   $$\frac{\tan^5 A + \tan^5 B + \tan^5 C}{\tan A + \tan B + \tan C} \ge 9.$$
3. Cho $\triangle ABC$ nhọn. Chứng minh:
   $$\frac{\tan^6 A + \tan^6 B + \tan^6 C}{\tan A + \tan B + \tan C} \ge 9\sqrt{3}.$$
   *(Đề thi HSG lớp 11 TP Hà Nội vòng 2, 1991–1992)*

*TRỊNH TUÂN (Thanh Hóa)*
