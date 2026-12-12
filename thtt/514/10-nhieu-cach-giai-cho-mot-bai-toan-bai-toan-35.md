---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán – Bài toán 35 & Đố vui"
slug: 10-nhieu-cach-giai-cho-mot-bai-toan-bai-toan-35
section: "Nhiều cách giải cho một bài toán"
author: "Phạm Duy Khánh, Lê Mai, Việt Hải & Đan Quỳnh"
issue: 514
month: "04"
year: 2020
magazine_pages: "42–44"
pages: [44, 45, 46]
lang: vi
permalink: /thtt/514/10-nhieu-cach-giai-cho-mot-bai-toan-bai-toan-35/
---

<figure class="thtt-fig thtt-header">
<img src="{{ '/public/thtt/514/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Bài toán 35

*Chứng minh rằng với mọi tam giác nhọn $ABC$ ta có:*

$$(\cos A + \cos B + \cos C)^2 \le \sin^2 A + \sin^2 B + \sin^2 C.$$

**Lời giải** *(Phạm Duy Khánh, GV THPT Quỳ Châu, Nghệ An).*

### Cách 1 (Phương pháp tam diện vuông)

<figure class="thtt-fig">
<img src="{{ '/public/thtt/514/figures/hinh-25-tam-dien-vuong.svg' | relative_url }}" alt="Tam diện vuông OABC với OA = a, OB = b, OC = c">
<figcaption>Tam diện vuông $OABC$.</figcaption>
</figure>

Xét tam diện vuông $OABC$ có $OA, OB, OC$ đôi một vuông góc và $OA = a, OB = b, OC = c$. Khi đó $AB = \sqrt{a^2 + b^2}$, $BC = \sqrt{b^2 + c^2}$, $CA = \sqrt{c^2 + a^2}$. Theo định lý cosin:

$$\cos A = \frac{a^2}{\sqrt{(a^2 + b^2)(a^2 + c^2)} }, \qquad \sin A = \sqrt{\frac{a^2b^2 + b^2c^2 + c^2a^2}{(a^2 + b^2)(a^2 + c^2)} },$$

và tương tự cho $\cos B, \cos C, \sin B, \sin C$. BĐT cần chứng minh tương đương với:

$$\left(a\sqrt{a^2b^2 + a^2c^2} + b\sqrt{b^2c^2 + b^2a^2} + c\sqrt{c^2a^2 + c^2b^2}\right)^2 \le 2(a^2 + b^2 + c^2)(a^2b^2 + b^2c^2 + c^2a^2),$$

đúng theo BĐT Bunyakovsky. Dấu bằng xảy ra khi $\triangle ABC$ đều.

### Cách 2 (Đưa về ba cạnh của tam giác)

BĐT tương đương với $2(\cos A\cos B + \cos B\cos C + \cos C\cos A) \le 1 + 4\cos A\cos B\cos C$. Thay định lý cosin với $BC = a, CA = b, AB = c$, ta đưa về:

$$\sum_{\text{cyc} } ca(a^2 + b^2 - c^2)(b^2 + c^2 - a^2) \le -a^6 - b^6 - c^6 + a^4(b^2 + c^2) + b^4(c^2 + a^2) + c^4(a^2 + b^2).$$

Theo BĐT Cauchy:

$$ab(c^2 + a^2 - b^2)(c^2 + b^2 - a^2) \le \frac{(a^2 + b^2)(c^4 - a^4 - b^4 + 2a^2b^2)}{2}.$$

Thiết lập hai BĐT tương tự rồi cộng theo vế, ta có điều phải chứng minh.

### Cách 3 (Chứng minh trực tiếp)

Ta cần chứng minh $\cos A\cos B + \cos B\cos C + \cos C\cos A \le \dfrac{1}{2} + 2\cos A\cos B\cos C$.
Trong ba số $\cos A - \dfrac{1}{2}, \cos B - \dfrac{1}{2}, \cos C - \dfrac{1}{2}$ luôn có hai số cùng dấu; giả sử $\left(\cos A - \dfrac{1}{2}\right)\left(\cos B - \dfrac{1}{2}\right) \ge 0$, suy ra:

$$2\cos A\cos B\cos C + \frac{1}{2}\cos C \ge \cos A\cos C + \cos B\cos C \quad (1).$$

Mặt khác, từ $1 = 2\cos A\cos B\cos C + \cos^2 A + \cos^2 B + \cos^2 C \ge 2\cos A\cos B\cos C + 2\cos A\cos B + \cos^2 C$, biến đổi thành $(1 + \cos C)(2\cos A\cos B + \cos C - 1) \le 0$, suy ra:

$$\frac{1}{2} - \frac{1}{2}\cos C \ge \cos A\cos B \quad (2).$$

Cộng (1) và (2) theo vế được điều phải chứng minh.

### Cách 4 (Phương pháp đại số)

Từ $\cos^2 A + \cos^2 B + \cos^2 C + 2\cos A\cos B\cos C = 1$ và đẳng thức $\dfrac{bc}{(a+b)(a+c)} + \dfrac{ca}{(b+c)(b+a)} + \dfrac{ab}{(c+a)(c+b)} + \dfrac{2abc}{(a+b)(b+c)(c+a)} = 1$, đặt $\cos A = \sqrt{\dfrac{bc}{(a+b)(a+c)} }$, $\cos B = \sqrt{\dfrac{ca}{(b+c)(b+a)} }$, $\cos C = \sqrt{\dfrac{ab}{(c+a)(c+b)} }$ ($a, b, c > 0$). BĐT quy về:

$$2a\sqrt{bc(a+b)(a+c)} + 2b\sqrt{ca(b+c)(b+a)} + 2c\sqrt{ab(c+a)(c+b)} \le (a+b)(b+c)(c+a) + 4abc.$$

Áp dụng BĐT Cauchy cho từng số hạng: $2a\sqrt{bc(a+b)(a+c)} \le a(ab + ba + 2bc)$, cộng ba BĐT tương tự ta thu được ngay vế phải.

### Cách 5 (Phương pháp dồn biến)

Giả sử $A \ge B \ge C$, khi đó $A \ge \dfrac{\pi}{3}$, nên $0 < \cos A \le \dfrac{1}{2}$ và $\dfrac{1}{2} \le \sin\dfrac{A}{2} < \dfrac{\sqrt{2} }{2}$. Xét $f(A, B, C) = 2(\cos A\cos B + \cos B\cos C + \cos C\cos A) - 1 - 4\cos A\cos B\cos C$. Ta tính được:

$$f(A, B, C) - f\left(A, \frac{B+C}{2}, \frac{B+C}{2}\right) = 4\cos A\sin\frac{A}{2}\left(\cos\frac{B-C}{2} - 1\right) + [1 - \cos(B-C)](2\cos A - 1) \le 0.$$

Cuối cùng đặt $t = \sin\dfrac{A}{2} \in \left[\dfrac{1}{2}; \dfrac{\sqrt{2} }{2}\right)$, ta chứng minh $f\left(A, \dfrac{B+C}{2}, \dfrac{B+C}{2}\right) \le 0 \Leftrightarrow (2t - 1)^2(2t^2 - 1) \le 0$ (luôn đúng vì $t < \dfrac{\sqrt{2} }{2}$).

*Nhận xét (Lê Mai):* Ngoài 5 cách giải của tác giả Phạm Duy Khánh, Tòa soạn không nhận được thêm lời giải nào cho bài toán này.

### Bài toán 37 *(Mời bạn đọc gửi lời giải trước ngày 31/5/2020)*

*Giải phương trình $\sqrt{x^2 + x + 1} + \sqrt{x^2 - x + 1} = 2$.*
— *Bùi Trung Hiếu (GV THPT Trần Hưng Đạo, Tứ Kỳ, Hải Dương)*

## Giải đáp Đố vui T7.2019: Phân chia hình vuông khuyết thành các phần bằng nhau

**Đề bài.** Cho hình vuông $ABCD$ cạnh $6\,\text{cm}$ bị khuyết một ô vuông đơn vị ($1 \times 1$). Hãy phân chia theo cạnh các ô vuông đơn vị thành: 1) Bảy hình đa giác bằng nhau; 2) Năm hình đa giác bằng nhau (hai đa giác bằng nhau nếu trùng khít qua phép dời hình hoặc đối xứng trục).

<figure class="thtt-fig">
<img src="{{ '/public/thtt/514/figures/hinh-26-do-vui-cat-hinh.svg' | relative_url }}" alt="Phân chia hình vuông 6x6 khuyết 1 ô thành 7 phần và 5 phần bằng nhau">
<figcaption>Lời giải phân chia thành 7 đa giác (mỗi hình 5 ô) và 5 đa giác (mỗi hình 7 ô) bằng nhau (Việt Hải, Hà Nội).</figcaption>
</figure>

## Đố vui! Năm Canh Tý và 2020

Hãy thay mỗi chữ cái trong đẳng thức

$$\text{CANH} + \text{TÝ} = 2020$$

bởi một chữ số thập phân khác $0$ và $2$ sao cho chữ cái khác nhau ứng với chữ số khác nhau. Bạn tìm được bao nhiêu đáp số?
— *Đan Quỳnh (Hà Nội)*
