---
layout: thtt_article
title: "Sử dụng công thức độ dài đoạn thẳng để giải một số bài toán cực trị"
slug: 01-su-dung-cong-thuc-do-dai-doan-thang-de-giai-mot-so-bai-toan-cuc-tri
section: "Dành cho Trung học cơ sở"
author: "Đỗ Quang Minh (GV THCS Nguyễn Bá Ngọc, An Xuân, Tuy An, Phú Yên)"
issue: 474
month: "12"
year: 2016
magazine_pages: "1–2"
pages: [3, 4]
lang: vi
permalink: /thtt/474/01-su-dung-cong-thuc-do-dai-doan-thang-de-giai-mot-so-bai-toan-cuc-tri/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/474/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

## I. Cơ sở lý thuyết

Có nhiều cách giải cho một bài toán cực trị đại số, nhưng ở đây chúng tôi muốn giới thiệu đến các bạn học sinh một cách giải khác đó là *"Sử dụng công thức độ dài đoạn thẳng để giải một số bài toán cực trị"*. Hy vọng rằng, các em có thêm một phương pháp khác (nhất là các bạn học sinh bậc THCS) để giải dạng toán này. Trước hết xin nhắc lại một số kiến thức bổ sung:

- Cho hai điểm $A(x_1; y_1)$, $B(x_2; y_2)$, ta có:
  + Công thức tính độ dài đoạn thẳng $AB$ là:
    $$AB = \sqrt{(x_1 - x_2)^2 + (y_1 - y_2)^2}.$$
  + Nếu $x_1 \neq x_2$, $y_1 \neq y_2$ thì phương trình đường thẳng $AB$ là:
    $$\frac{x - x_1}{x_2 - x_1} = \frac{y - y_1}{y_2 - y_1}.$$
- Trong mặt phẳng $Oxy$ cho đường thẳng $d$ đi qua hai điểm $A_1$ và $A_n$. Một đường gấp khúc liên tiếp nhau gồm $n - 1$ đoạn thẳng mà điểm đầu của đoạn thẳng thứ nhất trùng với $A_1$, điểm cuối của đoạn thẳng cuối trùng với $A_n$. Thế thì:
  $$A_1 A_2 + A_2 A_3 + \dots + A_{n-2} A_{n-1} + A_{n-1} A_n \ge A_1 A_n.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/474/figures/hinh-01-duong-gap-khuc.svg' | relative_url }}" alt="Đường gấp khúc A1A2...An trong mặt phẳng Oxy">
  <figcaption>Đường gấp khúc $A_1 A_2 \dots A_n$ trong mặt phẳng $Oxy$</figcaption>
</figure>

Đẳng thức xảy ra khi các điểm $A_1, A_2, \dots, A_{n-1}, A_n$ (theo thứ tự đó) đều thuộc đoạn thẳng nối điểm $A_1$ với điểm $A_n$.

## II. Một vài bài toán minh họa

### Bài 1
Tìm giá trị nhỏ nhất của hàm số:

$$y = \sqrt{2x^2 - 2x + 1} + \sqrt{2x^2 - (\sqrt{3} - 1)x + 1} + \sqrt{2x^2 + (\sqrt{3} + 1)x + 1}.$$

**Lời giải.** Ta biểu diễn hàm số $y$ dưới dạng:

$$y = \sqrt{(x - 0)^2 + (x - 1)^2} + \sqrt{\left(x - \frac{\sqrt{3}}{2}\right)^2 + \left(x + \frac{1}{2}\right)^2} + \sqrt{\left(x + \frac{\sqrt{3}}{2}\right)^2 + \left(x + \frac{1}{2}\right)^2}.$$

Nếu trong mặt phẳng tọa độ $Oxy$ xét các điểm $O(0; 0)$, $A(0; 1)$, $B\left(\dfrac{\sqrt{3}}{2}; -\dfrac{1}{2}\right)$, $C\left(-\dfrac{\sqrt{3}}{2}; -\dfrac{1}{2}\right)$ và $M(x; x)$ (bạn đọc tự vẽ hình) thì:

$$y = MA + MB + MC.$$

Dễ kiểm tra $AB = AC = BC = \sqrt{3}$; $OA = OB = OC = 1$. Suy ra tam giác $ABC$ đều với tâm là gốc tọa độ $O$. Mặt khác nếu $\triangle ABC$ đều thì:

$$y = MA + MB + MC \ge OA + OB + OC$$

(Bổ đề tam giác đều). Do đó $y \ge 3$. Đẳng thức xảy ra khi và chỉ khi $M \equiv O \Leftrightarrow x = 0$. Vậy $\min y = 3$, khi $x = 0$.

### Bài 2
Tìm giá trị nhỏ nhất của hàm số:

$$y = \sqrt{x^2 + x + 1} + \sqrt{x^2 - x + 1}.$$

**Lời giải.** Biểu thức $y$ được viết lại:

$$y = \sqrt{\left(x + \frac{1}{2}\right)^2 + \left(0 - \frac{\sqrt{3}}{2}\right)^2} + \sqrt{\left(x - \frac{1}{2}\right)^2 + \left(0 + \frac{\sqrt{3}}{2}\right)^2}.$$

Vì thế, trong mặt phẳng tọa độ $Oxy$, ta xét các điểm: $O(0; 0)$; $A\left(-\dfrac{1}{2}; \dfrac{\sqrt{3}}{2}\right)$; $B\left(\dfrac{1}{2}; -\dfrac{\sqrt{3}}{2}\right)$ và điểm $M(x; 0)$ (dễ thấy $A, B$ nằm khác phía đối với trục hoành và ba điểm $A, O, B$ thẳng hàng).

Khi đó $y = MA + MB \ge AB = 2$. Đẳng thức xảy ra khi và chỉ khi $M \equiv O \Leftrightarrow x = 0$.

Vậy $\min y = 2$ khi $x = 0$.

### Bài 3
Cho ba số dương $x, y, z$ thỏa mãn điều kiện $x + y + z \le 1$. Tìm giá trị nhỏ nhất của biểu thức:

$$u = \sqrt{x^2 + \frac{1}{x^2}} + \sqrt{y^2 + \frac{1}{y^2}} + \sqrt{z^2 + \frac{1}{z^2}}.$$

**Lời giải.** Biểu thức $u$ được viết lại dưới dạng:

$$u = \sqrt{(0 - \sqrt{2})^2 + \left(x - \frac{1}{x}\right)^2} + \sqrt{(0 - \sqrt{2})^2 + \left(y - \frac{1}{y}\right)^2} + \sqrt{(0 - \sqrt{2})^2 + \left(z - \frac{1}{z}\right)^2}.$$

Vì vậy, trong mặt phẳng tọa độ $Oxy$ ta xét các điểm: $O(0; 0)$; $A_1\left(\sqrt{2}; \dfrac{1}{x} - x\right)$; $A_2\left(2\sqrt{2}; \dfrac{1}{x} - x + \dfrac{1}{y} - y\right)$; $A_3\left(3\sqrt{2}; \dfrac{1}{x} - x + \dfrac{1}{y} - y + \dfrac{1}{z} - z\right)$.

Khi đó:

$$OA_1 = \sqrt{(0 - \sqrt{2})^2 + \left(x - \frac{1}{x}\right)^2}; \quad A_1 A_2 = \sqrt{(0 - \sqrt{2})^2 + \left(y - \frac{1}{y}\right)^2}; \quad A_2 A_3 = \sqrt{(0 - \sqrt{2})^2 + \left(z - \frac{1}{z}\right)^2}.$$

Để ý rằng:

$$\frac{1}{x} - x + \frac{1}{y} - y + \frac{1}{z} - z = \frac{1}{x} + \frac{1}{y} + \frac{1}{z} - (x + y + z)$$

$$= \left(\frac{1}{x} + 9x\right) + \left(\frac{1}{y} + 9y\right) + \left(\frac{1}{z} + 9z\right) - 10(x + y + z) \ge 18 - 10 = 8$$

(áp dụng bất đẳng thức Cauchy và $x + y + z \le 1$). Khi đó, ta luôn có:

$$u = OA_1 + A_1 A_2 + A_2 A_3 \ge OA_3 \ge \sqrt{(3\sqrt{2})^2 + 8^2} = \sqrt{82}.$$

Đẳng thức xảy ra khi và chỉ khi:

$$\frac{1}{x} = 9x;\quad \frac{1}{y} = 9y;\quad \frac{1}{z} = 9z;\quad x + y + z = 1 \Leftrightarrow x = y = z = \frac{1}{3}.$$

Vậy $\min u = \sqrt{82}$ khi $x = y = z = \dfrac{1}{3}$.

### Bài 4
Cho các số dương $a, b, c$ thỏa mãn $a + 2b + 3c = 2$. Tìm giá trị nhỏ nhất của biểu thức:

$$y = \sqrt{a^2 + 1} + 2\sqrt{b^2 + 1} + 3\sqrt{c^2 + 1}.$$

**Lời giải.** Biểu thức $y$ được viết lại dưới dạng:

$$y = \sqrt{a^2 + 1^2} + \sqrt{(2b)^2 + 2^2} + \sqrt{(3c)^2 + 3^2}.$$

Vì thế, trong mặt phẳng tọa độ $Oxy$ ta xét các điểm sau: $O(0; 0)$; $A_1(a; 1)$; $A_2(a + 2b; 3)$; $A_3(a + 2b + 3c; 6)$.

Khi đó $OA_1 = \sqrt{a^2 + 1^2}$; $A_1 A_2 = \sqrt{(2b)^2 + 2^2}$; $A_2 A_3 = \sqrt{(3c)^2 + 3^2}$; $OA_3 = \sqrt{2^2 + 6^2} = 2\sqrt{10}$.

$$\Rightarrow y = OA_1 + A_1 A_2 + A_2 A_3 \ge OA_3, \text{ hay } y \ge 2\sqrt{10}.$$

Đẳng thức xảy ra khi hai điểm $A_1, A_2$ đều thuộc đường thẳng $d$ đi qua hai điểm $O$ và $A_3$. Dễ thấy phương trình của đường thẳng $d$ là $y = 3x$ (bạn đọc tự vẽ hình). Điều kiện để hai điểm $A_1, A_2$ thuộc $(d)$ là:

$$a, b, c > 0;\; a + 2b + 3c = 2;\; 1 = 3a;\; 3 = 3(a + 2b) \Leftrightarrow a = b = c = \frac{1}{3}.$$

Vậy $\min y = 2\sqrt{10}$ khi $a = b = c = \dfrac{1}{3}$.

Trong bài báo này mới chỉ đưa ra một phần nhỏ trong việc sử dụng công thức tính độ dài đoạn thẳng để giải bài toán cực trị mà thôi. Hy vọng rằng, chúng ta chịu khó để tìm được nhiều ứng dụng thú vị khác từ công thức tính độ dài đoạn thẳng, chúc các bạn thành công. Sau đây xin giới thiệu một vài bài tập áp dụng.

## Bài tập

1. Cho các số dương $x, y, z$ thỏa mãn $x + y + z = 1$. Tìm giá trị nhỏ nhất của hàm số:
   $$y = \sqrt{x^2 + 1} + \sqrt{y^2 + 1} + \sqrt{z^2 + 1}.$$
2. Tìm $m$ để phương trình sau có nghiệm:
   $$\sqrt{x^2 + x + 1} - \sqrt{x^2 - x + 1} = m.$$
