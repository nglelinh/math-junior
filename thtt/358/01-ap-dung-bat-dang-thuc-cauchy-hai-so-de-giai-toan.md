---
layout: thtt_article
title: "Áp dụng bất đẳng thức Cauchy hai số để giải toán"
slug: "01-ap-dung-bat-dang-thuc-cauchy-hai-so-de-giai-toan"
section: "Dành cho Trung học cơ sở"
author: "Trần Tuấn Anh (Khoa Toán – Tin, ĐHKHTN, ĐHQG TP. Hồ Chí Minh)"
issue: 358
month: "04"
year: 2007
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/358/01-ap-dung-bat-dang-thuc-cauchy-hai-so-de-giai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/358/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Trước hết ta nhắc lại các dạng bất đẳng thức (BĐT) Cauchy hai số thường gặp:

- *Dạng 1:* $ab \le \dfrac{a^2 + b^2}{2}$ (1). Đẳng thức xảy ra khi và chỉ khi $a = b$.
- *Dạng 2:* $\sqrt{ab} \le \dfrac{a + b}{2}$ với $a \ge 0, b \ge 0$ (2). Đẳng thức xảy ra khi và chỉ khi $a = b$.

Bây giờ ta ứng dụng BĐT Cauchy hai số để giải các bài toán sau đây.

### Bài toán 1

*Cho $a, b, c$ là các số thực dương sao cho $a \ge c, b \ge c$. Chứng minh rằng*

$$\sqrt{c(a - c)} + \sqrt{c(b - c)} \le \sqrt{ab}.$$

**Lời giải.** BĐT cần chứng minh tương đương với

$$\sqrt{\frac{c}{b}\cdot\frac{a-c}{a}} + \sqrt{\frac{c}{a}\cdot\frac{b-c}{b}} \le 1.$$

Áp dụng BĐT (2) ta có

$$\sqrt{\frac{c}{b}\cdot\frac{a-c}{a}} \le \frac{1}{2}\left(\frac{c}{b} + \frac{a-c}{a}\right) = \frac{1}{2}\left(1 + \frac{c}{b} - \frac{c}{a}\right),$$

$$\sqrt{\frac{c}{a}\cdot\frac{b-c}{b}} \le \frac{1}{2}\left(\frac{c}{a} + \frac{b-c}{b}\right) = \frac{1}{2}\left(1 + \frac{c}{a} - \frac{c}{b}\right).$$

Cộng theo vế hai BĐT trên ta có điều cần chứng minh. Đẳng thức xảy ra khi và chỉ khi $\dfrac{c}{b} = \dfrac{a-c}{a}$ và $\dfrac{c}{a} = \dfrac{b-c}{b}$, tức là $c = \dfrac{ab}{a+b}$. $\square$

### Bài toán 2

*Cho $a, b$ là các số thực dương. Chứng minh rằng*

$$\frac{a^2}{b} + \frac{b^2}{a} \ge \sqrt{2(a^2 + b^2)}.$$

**Lời giải.** BĐT cần chứng minh tương đương với $a^3 + b^3 \ge ab\sqrt{2(a^2 + b^2)}$, hay

$$(a + b)(a^2 + b^2 - ab) \ge \sqrt{ab}\cdot\sqrt{2ab(a^2 + b^2)}.$$

Áp dụng các BĐT (1) và (2) ta có $0 < \sqrt{ab} \le \dfrac{a+b}{2}$ và

$$0 < \sqrt{2ab(a^2 + b^2)} \le \frac{2ab + (a^2 + b^2)}{2} \le a^2 + b^2 \le 2(a^2 + b^2 - ab).$$

Nhân theo vế hai BĐT trên ta có BĐT cần chứng minh. Đẳng thức xảy ra khi và chỉ khi $a = b > 0$. $\square$

### Bài toán 3

*Cho $a, b$ là các số thực dương. Chứng minh rằng*

$$\frac{a^2}{b} + \frac{b^2}{a} + 7(a + b) \ge 8\sqrt{2(a^2 + b^2)}.$$

**Lời giải.** BĐT cần chứng minh tương đương với $a^3 + b^3 + 7ab(a+b) \ge 8ab\sqrt{2(a^2+b^2)}$, hay

$$(a + b)(a^2 + b^2 + 6ab) \ge 8\sqrt{ab}\cdot\sqrt{2ab(a^2 + b^2)} \qquad (3).$$

Áp dụng các BĐT (1) và (2) ta có

$$0 < \sqrt{2ab(a^2 + b^2)} \le \frac{2ab + (a^2 + b^2)}{2} = \frac{(a + b)^2}{2}.$$

Từ đó suy ra bất đẳng thức (3) đúng nếu ta có $(a + b)(a^2 + b^2 + 6ab) \ge 4\sqrt{ab}(a + b)^2$ hay $(a + b)^2 + 4ab \ge 4\sqrt{ab}(a + b)$.

Áp dụng BĐT (2) ta có

$$(a + b)^2 + 4ab \ge 2\sqrt{(a + b)^2 \cdot 4ab} = 4\sqrt{ab}(a + b).$$

Từ đó ta có BĐT cần chứng minh. Đẳng thức xảy ra khi và chỉ khi $a = b > 0$. $\square$

### Bài toán 4

*Cho $a, b, c$ là các số thực dương. Chứng minh rằng*

$$\frac{a^3}{a^2 + b^2} + \frac{b^3}{b^2 + c^2} + \frac{c^3}{c^2 + a^2} \ge \frac{a + b + c}{2}.$$

**Lời giải.** BĐT cần chứng minh tương đương với

$$\left(a - \frac{a^3}{a^2+b^2}\right) + \left(b - \frac{b^3}{b^2+c^2}\right) + \left(c - \frac{c^3}{c^2+a^2}\right) \le \frac{a + b + c}{2}$$

hay $\dfrac{ab^2}{a^2+b^2} + \dfrac{bc^2}{b^2+c^2} + \dfrac{ca^2}{c^2+a^2} \le \dfrac{a+b+c}{2}$.

Áp dụng BĐT (1) ta có $\dfrac{ab^2}{a^2+b^2} = b\cdot\dfrac{ab}{a^2+b^2} \le b\cdot\dfrac{a^2+b^2}{2(a^2+b^2)}$ nên $\dfrac{ab^2}{a^2+b^2} \le \dfrac{b}{2}$. Tương tự $\dfrac{bc^2}{b^2+c^2} \le \dfrac{c}{2}$ và $\dfrac{ca^2}{c^2+a^2} \le \dfrac{a}{2}$.

Cộng theo vế các bất đẳng thức trên ta có bất đẳng thức cần chứng minh. Đẳng thức xảy ra khi và chỉ khi $a = b = c > 0$. $\square$

### Bài toán 5

*Cho $a, b, c$ là các số thực dương sao cho $abc \ge 1$. Chứng minh rằng*

$$\frac{a^5 - a^2}{a^5 + b^2 + c^2} + \frac{b^5 - b^2}{b^5 + c^2 + a^2} + \frac{c^5 - c^2}{c^5 + a^2 + b^2} \ge 0.$$

*(Thi Olympic Toán quốc tế lần thứ 46 – năm 2005)*

**Lời giải.** BĐT cần chứng minh tương đương với

$$\left(1 - \frac{a^5 - a^2}{a^5 + b^2 + c^2}\right) + \left(1 - \frac{b^5 - b^2}{b^5 + c^2 + a^2}\right) + \left(1 - \frac{c^5 - c^2}{c^5 + a^2 + b^2}\right) \le 3$$

hay

$$\frac{1}{a^5 + b^2 + c^2} + \frac{1}{b^5 + c^2 + a^2} + \frac{1}{c^5 + a^2 + b^2} \le \frac{3}{a^2 + b^2 + c^2} \qquad (4).$$

Từ $abc \ge 1$ và áp dụng BĐT (1) ta có

$$\frac{1}{a^5 + b^2 + c^2} \le \frac{1}{\dfrac{a^5}{abc} + b^2 + c^2} = \frac{1}{\dfrac{a^4}{bc} + b^2 + c^2} \le \frac{1}{\dfrac{2a^4}{b^2 + c^2} + b^2 + c^2} = \frac{b^2 + c^2}{2a^4 + (b^2 + c^2)^2}.$$

Do $4u^2 + v^2 \ge 4uv \Leftrightarrow 4u^2 + v^2 \ge \dfrac{2}{3}(u + v)^2$ nên $2a^4 + (b^2 + c^2)^2 \ge \dfrac{2}{3}(a^2 + b^2 + c^2)^2$. Suy ra

$$\frac{1}{a^5 + b^2 + c^2} \le \frac{3(b^2 + c^2)}{2(a^2 + b^2 + c^2)^2}.$$

Tương tự $\dfrac{1}{b^5 + c^2 + a^2} \le \dfrac{3(c^2 + a^2)}{2(a^2 + b^2 + c^2)^2}$, $\dfrac{1}{c^5 + a^2 + b^2} \le \dfrac{3(a^2 + b^2)}{2(a^2 + b^2 + c^2)^2}$.

Cộng theo vế ba BĐT trên, ta được BĐT (4). Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. $\square$

### Bài tập tự luyện

Cuối cùng, mời các bạn áp dụng BĐT Cauchy hai số để giải quyết các bài toán sau đây. Cho $a, b, c$ là các số thực dương. Chứng minh rằng:
1) Nếu $a + b + c = 1$ thì $\sqrt{\dfrac{ab}{c + ab}} + \sqrt{\dfrac{bc}{a + bc}} + \sqrt{\dfrac{ca}{b + ca}} \le \dfrac{3}{2}$;
2) $(ab + c^2)(bc + a^2)(ca + b^2) \ge abc(a+b)(b+c)(c+a)$;
3) $\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a} \ge \dfrac{a+b}{b+c} + \dfrac{b+c}{a+b} + 1$.
