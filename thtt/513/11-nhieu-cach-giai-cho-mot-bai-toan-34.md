---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Bài toán 34 & Bài toán 36"
slug: 11-nhieu-cach-giai-cho-mot-bai-toan-34
section: "Nhiều cách giải cho một bài toán"
author: "Đoàn Cát Nhơn, Lê Mai & Nhóm HTS"
issue: 513
month: 3
year: 2020
magazine_pages: "44–45"
lang: vi
permalink: /thtt/513/11-nhieu-cach-giai-cho-mot-bai-toan-34/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/513/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Minh họa chuyên mục Nhiều cách giải cho một bài toán">
  <figcaption>Chuyên mục Nhiều cách giải cho một bài toán — Số 513 (3/2020)</figcaption>
</figure>

## Bài toán 34

**Đề bài.** Cho $a, b, c > 0$ thỏa mãn $a + b + c = 1$. Chứng minh rằng
$$P = \frac{a}{(b+c)^2} + \frac{b}{(c+a)^2} + \frac{c}{(a+b)^2} \ge \frac{9}{4}.$$

**Bổ đề.** Với mọi $a, b, c > 0$:
$$\frac{a}{b+c} + \frac{b}{c+a} + \frac{c}{a+b} \ge \frac{3}{2} \quad (\text{Nesbitt}), \qquad a^2 + b^2 + c^2 \ge \frac{(a+b+c)^2}{3} \ge ab + bc + ca.$$

**Cách 1.** Áp dụng AM–GM cho hai số dương: $\dfrac{a}{(b+c)^2} + \dfrac{9a}{4} \ge 3\dfrac{a}{b+c}$. Cộng tương tự ba bất đẳng thức và dùng Nesbitt:
$$P + \frac{9}{4}(a+b+c) \ge 3\cdot \frac{3}{2} = \frac{9}{2} \implies P \ge \frac{9}{4}.$$

**Cách 2.** Áp dụng AM–GM cho ba số dương:
$$\frac{a}{(b+c)^2} + \frac{27a(b+c)}{8} + \frac{27a(b+c)}{8} \ge \frac{27}{4}a \implies \frac{a}{(b+c)^2} + \frac{27}{4}a(b+c) \ge \frac{27}{4}a.$$
Cộng tương tự ba bất đẳng thức rồi dùng $ab+bc+ca \le \dfrac{(a+b+c)^2}{3} = \dfrac{1}{3}$:
$$P \ge \frac{27}{4} - \frac{27}{2}(ab+bc+ca) \ge \frac{27}{4} - \frac{9}{2} = \frac{9}{4}.$$

**Cách 3.** Dùng bất đẳng thức Cauchy–Schwarz (Bunyakovsky):
$$\left(\frac{a}{b+c} + \frac{b}{c+a} + \frac{c}{a+b}\right)^2 \le \left(\frac{a}{(b+c)^2} + \frac{b}{(c+a)^2} + \frac{c}{(a+b)^2}\right)(a+b+c) = P \implies P \ge \left(\frac{3}{2}\right)^2 = \frac{9}{4}.$$

**Cách 4.** Biến đổi và dùng AM–GM cho mẫu số:
$$\frac{a}{(b+c)^2} = \frac{2a^2}{2a(1-a)(1-a)} \ge \frac{2a^2}{\left(\frac{2a+1-a+1-a}{3}\right)^3} = \frac{27}{4}a^2.$$
Cộng ba bất đẳng thức: $P \ge \dfrac{27}{4}(a^2+b^2+c^2) \ge \dfrac{27}{4}\cdot \dfrac{1}{3} = \dfrac{9}{4}$.

**Cách 5.** Xét hiệu
$$\frac{a}{(b+c)^2} - \frac{1}{a} = \frac{2a-1}{a(1-a)^2} = \frac{2(2a-1)}{2a(1-a)(1-a)} \ge \frac{27}{4}(2a-1).$$
Cộng lại: $P - \left(\dfrac{1}{a}+\dfrac{1}{b}+\dfrac{1}{c}\right) \ge -\dfrac{27}{4} \implies P \ge \dfrac{9}{a+b+c} - \dfrac{27}{4} = \dfrac{9}{4}$.

**Cách 6.** Tách $\dfrac{a}{(b+c)^2} = \dfrac{a(a+b+c)}{(b+c)^2} = \dfrac{a^2}{(b+c)^2} + \dfrac{a}{b+c}$, sau đó cộng lại và dùng bất đẳng thức $x^2+y^2+z^2 \ge \dfrac{(x+y+z)^2}{3}$ cùng Nesbitt:
$$P \ge \frac{1}{3}\left(\frac{a}{b+c}+\frac{b}{c+a}+\frac{c}{a+b}\right)^2 + \left(\frac{a}{b+c}+\frac{b}{c+a}+\frac{c}{a+b}\right) \ge \frac{(3/2)^2}{3} + \frac{3}{2} = \frac{9}{4}.$$

**Cách 7 (phương pháp tiếp tuyến).** Với $0 < a < 1$, chứng minh bất đẳng thức phụ $\dfrac{a}{(1-a)^2} \ge \dfrac{3}{4} + \dfrac{3}{2}(3a-1)$ (tương đương $(3a-1)^2(3-2a) \ge 0$, luôn đúng). Cộng ba bất đẳng thức thu được $P \ge \dfrac{9}{4} + \dfrac{3}{2}(3(a+b+c)-3) = \dfrac{9}{4}$.

Trong cả 7 cách, đẳng thức xảy ra khi và chỉ khi $a = b = c = \dfrac{1}{3}$.
*(Đoàn Cát Nhơn — GV THCS P. Bình Định, TX. An Nhơn, Bình Định)*

*Nhận xét (Lê Mai — Hà Nội):* Ngoài 7 cách trên còn có thể dùng bất đẳng thức hoán vị; Tòa soạn nhận thêm nhiều lời giải hay từ Quảng Trị, Thừa Thiên Huế, Bình Định, Bến Tre.

## Bài toán 36 (Mời bạn đọc gửi lời giải)

Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thang vuông tại $A$ và $B$, biết $AB = BC = a$, $AD = 2a$, $SA = a\sqrt{3}$ và $SA \perp (ABCD)$. Gọi $M, N$ lần lượt là trung điểm của $SB$ và $SA$. Tính thể tích khối tứ diện $MNCD$ theo $a$.
*(Nhóm HTS — lớp 12 Toán, THPT chuyên Chu Văn An, Bình Định; hạn gửi: 30/4/2020)*
