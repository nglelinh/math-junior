---
layout: thtt_article
title: "Một ứng dụng của bất đẳng thức Cauchy"
slug: "04-mot-ung-dung-cua-bat-dang-thuc-cauchy"
section: "Phương pháp giải toán"
author: "Nguyễn Vũ Lương"
issue: 341
month: "11"
year: 2005
magazine_pages: "6–7"
pages: "6–7"
lang: vi
permalink: /thtt/341/04-mot-ung-dung-cua-bat-dang-thuc-cauchy/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/341/photos/banner-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

*Nguyễn Vũ Lương (GV khối PT chuyên Toán – Tin, ĐHKHTN – ĐHQG Hà Nội)*

Khi xây dựng các bất đẳng thức (BĐT), nếu coi các biểu thức là các biến số trong các dạng của BĐT Cauchy chúng ta sẽ thu được nhiều BĐT mới. Trong bài này chúng tôi nêu ứng dụng của BĐT Cauchy để chứng minh một số BĐT có biến ràng buộc bởi một hệ thức hoặc các biến không bị ràng buộc bởi hệ thức nào.

## Trường hợp 1: Các biến bị ràng buộc

**Bài toán 1.** *Giả sử $x_1, x_2, \dots, x_n$ là các số thực dương thỏa mãn điều kiện $\displaystyle\sum_{i=1}^n \frac{x_i}{1 + x_i} = 1$. Chứng minh rằng*
$$\prod_{i=1}^n x_i \le \frac{1}{(n - 1)^n}.$$

**Giải.** Từ giả thiết và áp dụng BĐT Cauchy, với $k = 1, \dots, n$ ta có:
$$\frac{1}{1 + x_k} = 1 - \frac{x_k}{1 + x_k} = \sum_{\substack{1 \le i \le n \\ i \ne k}} \frac{x_i}{1 + x_i} \ge (n - 1)\left(\prod_{\substack{1 \le i \le n \\ i \ne k}} \frac{x_i}{1 + x_i}\right)^{\frac{1}{n-1}}.$$
Nhân theo từng vế $n$ BĐT trên, ta thu được
$$\prod_{k=1}^n \frac{1}{1 + x_k} \ge (n - 1)^n \prod_{i=1}^n \frac{x_i}{1 + x_i} \iff \prod_{i=1}^n x_i \le \frac{1}{(n - 1)^n}$$
(điều phải chứng minh).

Một số trường hợp đặc biệt của BĐT trên lại là các bài tập khó nếu chứng minh trực tiếp. Chẳng hạn như các bài toán sau đây.

**Bài toán 2.** *Giả sử $a, b, c$ là các số thực dương thỏa mãn điều kiện $\dfrac{a}{1 + a} + \dfrac{2b}{1 + b} + \dfrac{3c}{1 + c} = 1$. Chứng minh rằng $ab^2 c^3 \le \dfrac{1}{5^6}$.*

**Giải.** Áp dụng kết quả bài toán 1 với điều kiện
$$\frac{a}{1 + a} + \frac{b}{1 + b} + \frac{b}{1 + b} + \frac{c}{1 + c} + \frac{c}{1 + c} + \frac{c}{1 + c} = 1$$
ta thu được $a \cdot b \cdot b \cdot c \cdot c \cdot c \le \dfrac{1}{5^6}$ (điều phải chứng minh).

Ở bài toán 1, nếu đặt $\dfrac{x_i}{1 + x_i} = y_i$ thì $x_i = \dfrac{y_i}{1 - y_i}$. Ta có bài toán sau:

**Bài toán 3.** *Giả sử $x_1, x_2, \dots, x_n$ là các số thực dương thỏa mãn điều kiện $\displaystyle\sum_{i=1}^n x_i = 1$. Chứng minh rằng*
$$\prod_{i=1}^n \frac{x_i}{1 - x_i} \le \frac{1}{(n - 1)^n}.$$

**Bài toán 4.** *Giả sử $a, b, c$ là các số thực dương thỏa mãn điều kiện $a + 2b + 3c = 1$. Chứng minh rằng $(1 - a)(1 - b)^2(1 - c)^3 \ge 5^6 ab^2 c^3$.*

**Giải.** Đặt $A = \dfrac{a}{1 - a}, B = \dfrac{b}{1 - b}, C = \dfrac{c}{1 - c}$ ta có
$$a = \frac{A}{1 + A}, \quad b = \frac{B}{1 + B}, \quad c = \frac{C}{1 + C}.$$
Áp dụng bài toán 2 suy ra điều phải chứng minh.

## Trường hợp 2: Các biến không bị ràng buộc

**Bài toán 5.** *Giả sử $a, b, c$ là các số thực dương, chứng minh rằng*
$$\sqrt{\frac{a}{b + c}} + \sqrt{\frac{b}{c + a}} + \sqrt{\frac{c}{a + b}} > 2.$$

**Giải.** Áp dụng BĐT Cauchy, ta có
$$a + (b + c) \ge 2\sqrt{a(b + c)} \iff \sqrt{\frac{a}{b + c}} \ge \frac{2a}{a + b + c}.$$
Tương tự, ta thu được
$$\sqrt{\frac{b}{c + a}} \ge \frac{2b}{a + b + c}, \qquad \sqrt{\frac{c}{a + b}} \ge \frac{2c}{a + b + c}.$$
Dấu bằng của ba BĐT trên không thể đồng thời xảy ra, vì khi đó có $a = b + c$, $b = c + a$, $c = a + b$ nên $a + b + c = 0$ (trái với giả thiết là $a, b, c$ đều là số dương). Từ đó suy ra
$$\sqrt{\frac{a}{b + c}} + \sqrt{\frac{b}{c + a}} + \sqrt{\frac{c}{a + b}} > 2.$$

**Bài toán 6.** *Giả sử $a, b, c$ là các số thực dương. Chứng minh rằng*
$$\sqrt[3]{\frac{a}{b + c}} + \sqrt[3]{\frac{b}{c + a}} + \sqrt[3]{\frac{c}{a + b}} > 2.$$

**Giải.** Đặt $\sqrt[3]{a} = \alpha$, $\sqrt[3]{b} = \beta$, $\sqrt[3]{c} = \gamma$, ta thu được $a = \alpha^{3/2}$ *(đúng hơn là $a = \alpha^3$, còn nếu đặt $\alpha = a^{2/3}, \beta = b^{2/3}, \gamma = c^{2/3}$ thì $a = \alpha^{3/2}, b = \beta^{3/2}, c = \gamma^{3/2}$ — đúng như phép biến đổi bên dưới)*.

Trước hết ta chứng minh
$$\sqrt[3]{\frac{a}{b + c}} > \sqrt{\frac{\alpha}{\beta + \gamma}}. \tag{1}$$
Ta có:
$$(1) \iff \frac{a^2}{(b + c)^2} > \frac{\alpha^3}{(\beta + \gamma)^3} \iff (\beta + \gamma)^3 > (b + c)^2$$
$$\iff \beta^3 + \gamma^3 + 3\beta\gamma(\beta + \gamma) > b^2 + c^2 + 2bc \iff 3\beta\gamma(\beta + \gamma) > 2bc. \tag{2}$$
Lại có $3\beta\gamma(\beta + \gamma) \ge 6(\beta\gamma)^{3/2} = 6bc > 2bc$. Vậy BĐT (2) đúng nên BĐT (1) đúng. Suy ra
$$\sqrt[3]{\frac{a}{b + c}} + \sqrt[3]{\frac{b}{c + a}} + \sqrt[3]{\frac{c}{a + b}} > \sqrt{\frac{\alpha}{\beta + \gamma}} + \sqrt{\frac{\beta}{\gamma + \alpha}} + \sqrt{\frac{\gamma}{\alpha + \beta}} > 2.$$

**Bài toán 7.** *Giả sử $a, b, c$ là các số thực dương. Chứng minh rằng*
$$\sqrt{\frac{a}{b + 2c}} + \sqrt{\frac{b}{a + 2c}} + 2\sqrt{\frac{c}{a + b + c}} > 2.$$

**Giải.** Sử dụng BĐT Cauchy ta có:
$$a + b + c + d \ge 2\sqrt{a(b + c + d)}, \qquad a + b + c + d \ge 2\sqrt{b(c + d + a)},$$
$$a + b + c + d \ge 2\sqrt{c(d + a + b)}, \qquad a + b + c + d \ge 2\sqrt{d(a + b + c)}.$$
Biến đổi tương tự cách giải bài toán 5, ta thu được
$$\sqrt{\frac{a}{b + c + d}} + \sqrt{\frac{b}{c + d + a}} + \sqrt{\frac{c}{d + a + b}} + \sqrt{\frac{d}{a + b + c}} > 2.$$
Chọn $d = c$, ta có BĐT cần chứng minh.

**Bài toán 8.** *Giả sử $a, b, c, d$ là các số thực dương. Chứng minh rằng*
$$Q = \sqrt[3]{\frac{a}{b + c + d}} + \sqrt[3]{\frac{b}{c + d + a}} + \sqrt[3]{\frac{c}{d + a + b}} + \sqrt[3]{\frac{d}{a + b + c}} > 2.$$

**Giải.** Đặt $\sqrt[3]{a^2} = \alpha, \sqrt[3]{b^2} = \beta, \sqrt[3]{c^2} = \gamma, \sqrt[3]{d^2} = \theta$ (khi đó $a = \alpha^{3/2}, b = \beta^{3/2}, c = \gamma^{3/2}, d = \theta^{3/2}$). Ta chứng minh
$$\sqrt[3]{\frac{a}{b + c + d}} > \sqrt{\frac{\alpha}{\beta + \gamma + \theta}}. \tag{3}$$
Thật vậy,
$$(3) \iff \frac{a^2}{(b + c + d)^2} > \frac{\alpha^3}{(\beta + \gamma + \theta)^3} \iff (\beta + \gamma + \theta)^3 > (b + c + d)^2$$
$$\iff (\beta + \gamma)^3 + \theta^3 + 3(\beta + \gamma)(\beta + \gamma + \theta)\theta > b^2 + c^2 + d^2 + 2(bc + cd + db)$$
$$\iff 3\beta\gamma(\beta + \gamma) + 3\beta\theta(\theta + \beta) + 3\gamma\theta(\theta + \gamma) + 6\beta\gamma\theta > 2(bc + cd + db). \tag{4}$$
Áp dụng BĐT Cauchy, ta có:
$$3\beta\gamma(\beta + \gamma) \ge 6(\beta\gamma)^{3/2} = 6bc > 2bc,$$
$$3\beta\theta(\theta + \beta) \ge 6(\theta\beta)^{3/2} = 6bd > 2bd,$$
$$3\gamma\theta(\theta + \gamma) \ge 6(\theta\gamma)^{3/2} = 6cd > 2cd, \qquad 6\beta\gamma\theta > 0.$$
Suy ra BĐT (4) đúng nên BĐT (3) đúng. Vậy ta thu được
$$Q > \sqrt{\frac{\alpha}{\beta + \gamma + \theta}} + \sqrt{\frac{\beta}{\gamma + \theta + \alpha}} + \sqrt{\frac{\gamma}{\theta + \alpha + \beta}} + \sqrt{\frac{\theta}{\alpha + \beta + \gamma}} > 2.$$

Từ kết quả bài toán 8, ta thu được BĐT khó hơn sau đây.

**Bài toán 9.** *Giả sử $a, b, c$ là các số thực dương. Chứng minh rằng*
$$\sqrt[3]{\frac{a}{b + 2c}} + \sqrt[3]{\frac{b}{a + 2c}} + 2\sqrt[3]{\frac{c}{a + b + c}} > 2.$$

Các bạn hãy xây dựng nên những BĐT mới phức tạp hơn bằng cách sử dụng BĐT Cauchy với các biến bị ràng buộc. Sau đó lại đặc biệt hóa các BĐT phức tạp đó sẽ có các BĐT mới.
