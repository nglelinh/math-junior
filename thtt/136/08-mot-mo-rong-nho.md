---
layout: thtt_article
title: "Một mở rộng nhỏ"
slug: "08-mot-mo-rong-nho"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Việt Quang (A010 ĐHTH Hà Nội)"
issue: 136
month: "3–4"
year: 1984
magazine_pages: "15–16"
lang: vi
permalink: /thtt/136/08-mot-mo-rong-nho/
---

Bài toán 6/106 của Báo *Toán học và tuổi trẻ* là:

Chứng minh rằng với mọi số tự nhiên $n$ ta có

$$\sqrt[n]{(n + 1)!} \ge 1 + \sqrt[n]{n!}. \tag{1}$$

Qua lời giải của Trần Duy Liên – $A_0 8$ ĐHTH Hà Nội, đăng trên số báo 109, tôi tìm thêm được một mở rộng nhỏ sau đây:

Rõ ràng bất đẳng thức $(1)$ tương đương với

$$1 \ge \sqrt[n]{\frac{1}{(n + 1)!}} + \sqrt[n]{\frac{n!}{(n + 1)!}}.$$

Nếu để ý, ta thấy bất đẳng thức $(1)$ chỉ là một bất đẳng thức đặc biệt của bất đẳng thức:

$$\sqrt[n]{(a_1 + 1)(a_2 + 1)\dots(a_n + 1)} \ge 1 + \sqrt[n]{a_1 a_2 \dots a_n} \qquad (a_i > 0) \tag{2}$$

ta sẽ chứng minh được $(1)$ nếu chứng minh được $(2)$. Ta chứng minh $(2)$ như sau:

Bất đẳng thức cần chứng minh tương đương với

$$1 \ge \sqrt[n]{\frac{1}{(a_1 + 1)(a_2 + 1)\dots(a_n + 1)}} + \sqrt[n]{\frac{a_1 a_2 \dots a_n}{(a_1 + 1)(a_2 + 1)\dots(a_n + 1)}}.$$

Áp dụng bất đẳng thức Côsi cho $n$ số dương ta có:

$$\sqrt[n]{\frac{1}{(a_1 + 1)\dots(a_n + 1)}} \le \frac{1}{n}\left(\frac{1}{a_1 + 1} + \dots + \frac{1}{a_n + 1}\right) \tag{*}$$

$$\sqrt[n]{\frac{a_1 \dots a_n}{(a_1 + 1)\dots(a_n + 1)}} \le \frac{1}{n}\left(\frac{a_1}{a_1 + 1} + \dots + \frac{a_n}{a_n + 1}\right). \tag{**}$$

Cộng $(*)$ và $(**)$ theo vế ta được kết quả cần chứng minh.

Bây giờ từ bất đẳng thức $(2)$ nếu thay số $1$ bằng số $b$ bất kỳ ($b > 0$) ta thấy bất đẳng thức vẫn đúng, tức là ta có:

$$\sqrt[n]{\prod_{i=1}^{n}(a_i + b)} \ge b + \sqrt[n]{\prod_{i=1}^{n} a_i} \tag{3}$$

(Chứng minh hoàn toàn tương tự).

Bây giờ nếu ở vế trái của $(*)$ và $(**)$ ta thay $1$ bằng $b_1, b_2, \dots, b_n$, $b_i > 0$, ta có các bất đẳng thức Côsi rộng hơn:

$$\sqrt[n]{\frac{b_1 \dots b_n}{(a_1 + b_1)\dots(a_n + b_n)}} \le \frac{1}{n}\left(\frac{b_1}{a_1 + b_1} + \dots + \frac{b_n}{a_n + b_n}\right) \tag{***}$$

$$\sqrt[n]{\frac{a_1 \dots a_n}{(a_1 + b_1)\dots(a_n + b_n)}} \le \frac{1}{n}\left(\frac{a_1}{a_1 + b_1} + \dots + \frac{a_n}{a_n + b_n}\right). \tag{****}$$

Cộng $(***)$ và $(****)$ theo vế và biến đổi, ta được bất đẳng thức

$$\sqrt[n]{(a_1 + b_1)\dots(a_n + b_n)} \ge \sqrt[n]{a_1 \dots a_n} + \sqrt[n]{b_1 \dots b_n}.$$

Bây giờ nếu để ý:

$$\frac{a}{a + b + \dots + l} + \frac{b}{a + b + \dots + l} + \dots + \frac{l}{a + b + \dots + l} = 1,$$

và ta viết $n$ bất đẳng thức dạng $(***)$ nhưng ở đây $a_i + b_i$ thay bằng tổng $m$ số hạng $(a_i + b_i + \dots + l_i)$, $i = 1, 2, \dots, n$. Sau đó ta cộng theo vế và biến đổi tương đương, ta được bất đẳng thức $(5)$ và cũng là bất đẳng thức tổng quát nhất:

$$\sqrt[n]{\prod_{i=1}^{n}(a_i + b_i + \dots + l_i)} \ge \sqrt[n]{\prod_{i=1}^{n} a_i} + \sqrt[n]{\prod_{i=1}^{n} b_i} + \dots + \sqrt[n]{\prod_{i=1}^{n} l_i}. \tag{5}$$

Bây giờ ta đặt:

$$\sqrt[n]{a_i} = x_i, \quad \sqrt[n]{b_i} = y_i, \quad \dots, \quad \sqrt[n]{l_i} = z_i$$

và biến bất đẳng thức $(5)$ về dạng

$$\prod_{i=1}^{n}(x_i^n + y_i^n + \dots + z_i^n) \ge \left(\prod_{i=1}^{n} x_i + \prod_{i=1}^{n} y_i + \dots + \prod_{i=1}^{n} z_i\right)^n. \tag{6}$$

- Nếu $n = 2$ thì ta được bất đẳng thức Bunhiacôpxki:

$$(x_1^2 + y_1^2 + \dots + z_1^2)(x_2^2 + y_2^2 + \dots + z_2^2) \ge (x_1 x_2 + y_1 y_2 + \dots + z_1 z_2)^2.$$

- Nếu $n = 3$ thì ta được

$$(x_1^3 + y_1^3 + \dots + z_1^3)(x_2^3 + y_2^3 + \dots + z_2^3)(x_3^3 + y_3^3 + \dots + z_3^3) \ge (x_1 x_2 x_3 + y_1 y_2 y_3 + \dots + z_1 z_2 z_3)^3$$

là bất đẳng thức mở rộng của bài số 5/129 trong báo *Toán học và tuổi trẻ* số 1 năm 1983.
