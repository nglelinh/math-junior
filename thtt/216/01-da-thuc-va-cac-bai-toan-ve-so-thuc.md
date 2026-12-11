---
layout: thtt_article
title: "Đa thức và các bài toán về số thực"
slug: "01-da-thuc-va-cac-bai-toan-ve-so-thuc"
section: "Dành cho các bạn Trung học Cơ sở"
author: "Nguyễn Văn Vĩnh (TP Hồ Chí Minh)"
issue: 216
month: "6"
year: 1995
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/216/01-da-thuc-va-cac-bai-toan-ve-so-thuc/
---

Trong các kì thi học sinh giỏi, thi vào các lớp chuyên toán thường có các bài toán chứng minh một số nào đó là số nguyên, hoặc là số vô tỉ. Bài viết này xin giới thiệu với các bạn một ứng dụng của đa thức để giải các bài toán loại này.

Trong chương trình bồi dưỡng học sinh giỏi, các bạn đã biết định lí sau đây và các hệ quả về đa thức.

**Định lí:** Nếu phân số tối giản $\dfrac{p}{q}$ ($p$ là số nguyên, $q$ là số tự nhiên khác $0$) là nghiệm của đa thức với hệ số nguyên
$$a_n x^n + a_{n-1} x^{n-1} + \dots + a_1 x + a_0 \qquad (a_n \ne 0) \tag{1}$$
thì $p$ là ước số của $a_0$ và $q$ là ước số của $a_n$.

**Hệ quả 1:** Mọi nghiệm nguyên của đa thức $(1)$ đều là ước số của hệ số tự do $a_0$.

**Hệ quả 2:** Mọi nghiệm hữu tỉ của đa thức với hệ số nguyên $x^n + a_{n-1} x^{n-1} + \dots + a_1 x + a_0$ đều là số nguyên.

Dựa vào định lí và các hệ quả này, có thể rút ra quy tắc sau đây để chứng minh một số $a$ cho trước là một số vô tỉ (hay là một số hữu tỉ):

- *Bước 1:* Lập một đa thức với hệ số nguyên có một nghiệm $x = a$.
- *Bước 2:* Chứng minh rằng hoặc là đa thức vừa tìm được không có nghiệm nguyên, hoặc là trong số tất cả các nghiệm nguyên có thể có của đa thức, không có nghiệm nào bằng $a$.

Dưới đây là một số bài toán vận dụng.

---

### Bài 1

Đặt
$$x = \sqrt[3]{a + \frac{a+1}{3}\sqrt{\frac{8a-1}{3}}} + \sqrt[3]{a - \frac{a+1}{3}\sqrt{\frac{8a-1}{3}}}.$$
Chứng minh rằng với mọi $a \ge \dfrac{1}{8}$ thì $x$ là một số tự nhiên *(Thi vào lớp 10 chuyên Toán TP Hồ Chí Minh 1982)*.

**Giải.** Ta có:
$$x^3 = 2a + (1 - 2a)x \iff x^3 + (2a - 1)x - 2a = 0,$$
như vậy $x$ chính là nghiệm của đa thức $x^3 + (2a - 1)x - 2a$ $(1)$.

Ta có $x^3 + (2a - 1)x - 2a = (x - 1)(x^2 + x + 2a)$. Xét đa thức bậc hai $x^2 + x + 2a$ có $\Delta = 1 - 8a$:
- Khi $a = \dfrac{1}{8}$, ta có $x = \sqrt[3]{\dfrac{1}{8}} + \sqrt[3]{\dfrac{1}{8}} = 1$.
- Khi $a > \dfrac{1}{8}$, ta có $1 - 8a < 0$ nên đa thức $(1)$ có nghiệm thực duy nhất $x = 1$.

Vậy với mọi $a \ge \dfrac{1}{8}$ ta có $x = 1$ là số tự nhiên.

---

### Bài 2

Chứng minh rằng số
$$x = \sqrt[3]{3 + \sqrt{9 + \frac{125}{27}}} - \sqrt[3]{-3 + \sqrt{9 + \frac{125}{27}}}$$
là một số hữu tỉ *(Thi học sinh giỏi TP Hồ Chí Minh vòng 1 – 1985)*.

**Giải.** Xét $x^3 = 6 - 5x$, hay $x^3 + 5x - 6 = 0$.

Suy ra $x$ là nghiệm của đa thức $x^3 + 5x - 6$ $(2)$. Ta có:
$$x^3 + 5x - 6 = (x - 1)(x^2 + x + 6).$$
Vì đa thức bậc hai $x^2 + x + 6$ không có nghiệm thực nên $x = 1$ là nghiệm thực duy nhất của đa thức $(2)$.

*Kết luận:* $x = 1$ là một số hữu tỉ.

---

### Bài 3

Chứng minh rằng số $a = \sqrt[3]{2} + \sqrt[3]{4}$ là số vô tỉ.

**Giải.** Xét $a^3 = 6 + 3\sqrt[3]{8}\,(\sqrt[3]{2} + \sqrt[3]{4})$, hay $a^3 - 6a - 6 = 0$.

Suy ra $a$ là nghiệm của đa thức $x^3 - 6x - 6$ $(3)$.

Số $a$ không phải là số hữu tỉ, vì giả sử ngược lại $a$ là số hữu tỉ thì theo hệ quả 2, $a$ phải là số nguyên. Dễ thấy $2 < \sqrt[3]{2} + \sqrt[3]{4} < 4$, tức là $2 < a < 4$. Suy ra $a = 3$. Nhưng $3$ lại không phải là nghiệm của đa thức $(3)$. Vô lí.

Điều vô lí chứng tỏ $\sqrt[3]{2} + \sqrt[3]{4}$ là số vô tỉ.

---

### Bài 4

Chứng minh rằng số $c = \sqrt{2} + \sqrt{3}$ là số vô tỉ.

**Giải.** Giả sử ngược lại $c$ là số hữu tỉ, ta có $c^2 = 5 + 2\sqrt{6}$. Suy ra $\sqrt{6} = \dfrac{c^2 - 5}{2}$ là một số hữu tỉ. Vô lí. Điều vô lí đó chứng tỏ $c = \sqrt{2} + \sqrt{3}$ là một số vô tỉ.

---

### Bài 5

Chứng minh rằng số $b = \sqrt[3]{2} + \sqrt[3]{3}$ là một số vô tỉ.

**Giải.** Giả sử ngược lại $b$ là một số hữu tỉ. Xét $b^3 = 5 + 3\sqrt[3]{6}\,(\sqrt[3]{2} + \sqrt[3]{3})$, do đó $b^3 = 5 + 3\sqrt[3]{6}\cdot b$. Suy ra $\sqrt[3]{6} = \dfrac{b^3 - 5}{3b}$ là một số hữu tỉ. Vô lí.

Điều vô lí đó chứng tỏ $b = \sqrt[3]{2} + \sqrt[3]{3}$ là một số vô tỉ.

Qua các bài toán trên đây, ta có thể đi tới mệnh đề tổng quát sau đây:

> **Mệnh đề:** Nếu $a$ và $b$ là các số tự nhiên thì số $c = \sqrt[3]{a} + \sqrt[3]{b}$ hoặc là một số tự nhiên, hoặc là một số vô tỉ.

Thật vậy, dễ dàng kiểm tra được rằng số $c = \sqrt[3]{a} + \sqrt[3]{b}$ là một nghiệm của đa thức với hệ số nguyên $(x^3 - a - b)^3 - 27ab x^3$. Theo hệ quả 2, nếu đa thức này có nghiệm hữu tỉ thì nghiệm đó phải là số nguyên. Do đó nếu nghiệm $c = \sqrt[3]{a} + \sqrt[3]{b}$ không phải là số nguyên thì $c$ phải là số vô tỉ.

Trong bài học «Số vô tỉ – Số thực» (Đại số 9 – 1994), các bạn đã biết các số $\sqrt{2}, \sqrt{6}, \sqrt[3]{3}$ là các số vô tỉ. Dưới đây chúng ta sẽ chứng minh bài toán tổng quát.

---

### Bài 6

Nếu $a$ là một số tự nhiên và $n$ là số tự nhiên, $n \ge 2$ thì $\sqrt[n]{a}$ hoặc là một số nguyên hoặc là một số vô tỉ.

**Giải.** Giả sử $\sqrt[n]{a}$ không phải là số nguyên. Dễ thấy $c = \sqrt[n]{a}$ là một nghiệm của đa thức với hệ số nguyên $x^n - a$. Đa thức này nếu có nghiệm hữu tỉ thì nghiệm đó phải là số nguyên. Nhưng theo giả sử $\sqrt[n]{a}$ không phải là số nguyên, do đó $\sqrt[n]{a}$ phải là số vô tỉ.

---

### Bài 7

Chứng minh rằng số $a = \sqrt[3]{23} + \sqrt[3]{123}$ là một số vô tỉ.

**Giải.** Bạn dễ dàng kiểm tra được:
$$\frac{5}{2} < \sqrt[3]{23} < 3, \qquad \frac{9}{2} < \sqrt[3]{123} < 5.$$
Cộng từng vế hai bất đẳng thức, ta có:
$$7 < \sqrt[3]{23} + \sqrt[3]{123} < 8.$$
Giữa hai số tự nhiên $7$ và $8$ không có số tự nhiên nào, theo mệnh đề trên ta suy ra $a$ là số vô tỉ.

---

### Bài 8

Trong các đa thức sau đây, xác định xem nghiệm nhỏ nhất của chúng là số hữu tỉ, hay là số vô tỉ?

a) $P(x) = x^6 + 2x^5 - 2x^4 + x^3 + 5x^2 - 6x - 1$;

b) $Q(x) = x^7 - 2x^6 + 2x^5 - x^4 - 5x^3 - 6x^2 - 6x + 1$.

**Giải.**

a) Nghiệm hữu tỉ của đa thức $P(x)$ nếu có thì chỉ có thể là $1$ hoặc $-1$. Nhận thấy $P(1) = 0$, do đó có thể phân tích:
$$P(x) = (x - 1)(x^5 + 3x^4 + x^3 + 2x^2 + 7x + 1).$$
Đa thức $x^5 + 3x^4 + x^3 + 2x^2 + 7x + 1$ có bậc lẻ nên phải có ít nhất một nghiệm thực. Mặt khác tất cả các hệ số của đa thức bậc lẻ đều dương, do đó nghiệm thực của đa thức phải là số âm, tức là nhỏ hơn $1$. Từ đó có thể kết luận nghiệm nhỏ nhất của đa thức $P(x)$ là số vô tỉ.

b) Ta có:
$$Q(x) = (x + 1)(x^6 - 3x^5 + 5x^4 - 6x^3 + x^2 - 7x + 1).$$
Đa thức $x^6 - 3x^5 + 5x^4 - 6x^3 + x^2 - 7x + 1$ không có nghiệm hữu tỉ. Mặt khác, dễ thấy nếu đa thức bậc chẵn này có nghiệm thực thì nghiệm đó phải dương. Vậy có thể đi tới kết luận: nghiệm nhỏ nhất của đa thức $Q(x)$ là số hữu tỉ (bằng $-1$).

---

### Bài 9

Hãy lập một đa thức với hệ số nguyên có một nghiệm là $a = \sqrt{2} + \sqrt{3}$.

**Giải.** Xét $a^2 = 5 + 2\sqrt{6}$, do đó $(a^2 - 5)^2 = 24$, hay $a^4 - 10a^2 + 1 = 0$. Như vậy $a = \sqrt{2} + \sqrt{3}$ là nghiệm của đa thức $x^4 - 10x^2 + 1$.

---

### Bài 10

Xác định xem số $c = \sqrt[3]{7 + 5\sqrt{2}} + \sqrt[3]{7 - 5\sqrt{2}}$ là số vô tỉ hay là số hữu tỉ.

**Giải.** Ta có $c^3 = 14 - 3c$, do đó $c^3 + 3c - 14 = 0$. Suy ra $c$ là nghiệm của đa thức với hệ số nguyên $P(x) = x^3 + 3x - 14$.

Nhận thấy $P(x) = (x - 2)(x^2 + 2x + 7)$, trong đó đa thức $x^2 + 2x + 7$ không có nghiệm thực. Điều này có nghĩa $x = 2$ là nghiệm thực duy nhất của $P(x)$.

*Kết luận:* $c = 2$ là số hữu tỉ.
