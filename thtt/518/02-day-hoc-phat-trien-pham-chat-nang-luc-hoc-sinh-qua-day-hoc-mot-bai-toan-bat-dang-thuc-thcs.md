---
layout: thtt_article
title: "Dạy học phát triển phẩm chất, năng lực học sinh thông qua dạy một bài toán bất đẳng thức ở bậc THCS"
slug: "02-day-hoc-phat-trien-pham-chat-nang-luc-hoc-sinh-qua-day-hoc-mot-bai-toan-bat-dang-thuc-thcs"
section: "Diễn đàn dạy học toán"
author: "Đỗ Quang Minh (GV THCS Đinh Tiên Hoàng, An Cư, Tuy An, Phú Yên)"
issue: 518
month: 8
year: 2020
magazine_pages: "6–7, 11"
pages: "6–7, 11"
lang: vi
permalink: /thtt/518/02-day-hoc-phat-trien-pham-chat-nang-luc-hoc-sinh-qua-day-hoc-mot-bai-toan-bat-dang-thuc-thcs/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Dạy học theo định hướng phát triển phẩm chất, năng lực học sinh là một vấn đề không đơn giản đối với thầy, cô giáo. Để làm được điều này, mỗi giáo viên chúng ta cần đầu tư thời gian, luôn tìm tòi và phát hiện những vấn đề mới lạ từ đó hướng học sinh khám phá những điều thú vị còn tìm ẩn từ bài toán ban đầu. Trong bài viết này chúng tôi xin trao đổi cùng đồng nghiệp việc dạy một bài toán đơn giản, qua đó định hướng phát triển phẩm chất, năng lực học sinh. Chúng ta hãy đến bài toán bất đẳng thức sau:

**Bài toán.** *Cho $a, b$ là các số dương. Chứng minh rằng: $a^3 + b^3 \ge ab(a + b)$ $(*)$.*

**Lời giải.** Với hai số dương $a, b$, ta có:
$$(*) \Leftrightarrow (a - b)(a^2 - b^2) \ge 0 \Leftrightarrow (a + b)(a - b)^2 \ge 0 \quad \text{luôn đúng.}$$
Đẳng thức xảy ra khi $a = b$.

**Nhận xét.** Đây là một bài toán cơ bản nên việc tìm nhiều lời giải là không khó. Nếu chúng ta chỉ dừng lại ở kết quả này thì việc dạy và học toán thật là đơn điệu và khô khan quá. Hơn nữa, qua lời giải trên ta thấy bất đẳng thức $(*)$ không chỉ đúng với $a, b$ là hai số dương mà còn đúng với mọi $a, b$ có tổng không âm. Sau đây là một số định hướng:

## ĐỊNH HƯỚNG 1. Khai thác kết quả bài toán ban đầu để tìm ra các bài toán mới

Chẳng hạn:

- Từ $(*)$ ta có:
$$3(a^3 + b^3) \ge 3ab(a + b) \Leftrightarrow 4(a^3 + b^3) \ge (a + b)^3 \Leftrightarrow \left(\frac{c}{a + b}\right)^3 \ge \frac{c^3}{4(a^3 + b^3)}$$
(với $a, b, c > 0$).

Tương tự, từ đó ta có kết quả sau:
$$\left(\frac{c}{a + b}\right)^3 + \left(\frac{a}{b + c}\right)^3 + \left(\frac{b}{c + a}\right)^3 \ge \frac{1}{4}\left(\frac{c^3}{a^3 + b^3} + \frac{a^3}{b^3 + c^3} + \frac{b^3}{c^3 + a^3}\right).$$

Kết hợp với bất đẳng thức Nesbitt, ta có bài toán mới sau:

**Bài toán 1.** *Cho $a, b, c > 0$. Chứng minh rằng:*
$$\left(\frac{a}{b + c}\right)^3 + \left(\frac{b}{c + a}\right)^3 + \left(\frac{c}{a + b}\right)^3 \ge \frac{3}{8}.$$

- Cũng từ
$$4(a^3 + b^3) \ge (a + b)^3 \Leftrightarrow \frac{1}{4(a^3 + b^3)} \le \frac{1}{(a + b)^3} \Leftrightarrow \frac{c}{\sqrt[3]{a^3 + b^3}} \le \frac{\sqrt[3]{4} \cdot c}{a + b} \quad (\text{với } c > 0),$$
kết hợp với bất đẳng thức trong tam giác:
$$\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} < 2,$$
ta lại có bài toán mới sau:

**Bài toán 2.** *Cho $a, b, c$ là độ dài ba cạnh của một tam giác. Chứng minh rằng:*
$$\frac{a}{\sqrt[3]{b^3 + c^3}} + \frac{b}{\sqrt[3]{c^3 + a^3}} + \frac{c}{\sqrt[3]{a^3 + b^3}} < 2\sqrt[3]{4}.$$

- Với $c > 0$, từ $(*)$ ta có:
$$a^3 + b^3 + abc \ge ab(a + b + c) \Leftrightarrow \frac{1}{a^3 + b^3 + abc} \le \frac{1}{ab(a + b + c)}.$$
Từ đó ta có các bài toán mới sau:

**Bài toán 3 (USA MO 1998).** *Chứng minh rằng với mọi số dương $a, b, c$ ta có:*
$$\frac{1}{a^3 + b^3 + abc} + \frac{1}{b^3 + c^3 + abc} + \frac{1}{c^3 + a^3 + abc} \le \frac{1}{abc}.$$

**Bài toán 4.** *Cho ba số dương $x, y, z$ thỏa mãn $xyz = 1$. Chứng minh rằng:*
$$\frac{1}{x + y + 1} + \frac{1}{y + z + 1} + \frac{1}{z + x + 1} \le 1.$$

*Gợi ý:* Đặt $x = a^3; y = b^3; z = c^3$.

**Bài toán 5 (IMO Shortlist 1996).** *Cho $x, y, z$ là ba số dương có tích bằng $1$. Chứng minh rằng:*
$$\frac{xy}{x^5 + y^5 + xy} + \frac{yz}{y^5 + z^5 + yz} + \frac{zx}{z^5 + x^5 + zx} \le 1.$$

*Gợi ý:* Ta chứng minh bất đẳng thức $a^5 + b^5 \ge a^2 b^2 (a + b)$, với mọi $a, b > 0$.

## ĐỊNH HƯỚNG 2. Quy lạ về quen

Chúng ta hãy bắt đầu từ các bài toán sau:

**Bài toán 6.** *Cho $a, b, c$ là các số dương, thỏa mãn $a + b + c = 3$. Tìm giá trị nhỏ nhất của biểu thức:*
$$P = \frac{a^3}{a^2 + b^2 + ab} + \frac{b^3}{b^2 + c^2 + bc} + \frac{c^3}{c^2 + a^2 + ca}.$$

*Nhận xét.* Ta tìm cách đưa bài toán trên về dạng $(*)$. Muốn vậy ta tìm mối liên hệ giữa tử và mẫu của mỗi phân thức và kết hợp với $a + b + c = 3$. Từ đó ta có lời giải sau:

**Lời giải.** Với hai số dương $a, b$, ta có:
$$a^3 + b^3 \ge ab(a + b) \Leftrightarrow a^3 \ge a^2 b + ab^2 - b^3$$
$$\Leftrightarrow 3a^3 \ge 2a^3 + a^2 b + ab^2 - b^3 = (2a - b)(a^2 + b^2 + ab)$$
$$\Leftrightarrow \frac{a^3}{a^2 + b^2 + ab} \ge \frac{2a - b}{3}.$$
Tương tự, ta cũng có:
$$\frac{b^3}{b^2 + c^2 + bc} \ge \frac{2b - c}{3}; \qquad \frac{c^3}{c^2 + a^2 + ca} \ge \frac{2c - a}{3}.$$
Do đó:
$$P \ge \frac{2a - b}{3} + \frac{2b - c}{3} + \frac{2c - a}{3} = \frac{a + b + c}{3} = 1.$$
Đẳng thức xảy ra $\Leftrightarrow a = b = c = 1$.

Vậy $\min P = 1 \Leftrightarrow a = b = c = 1$.

**Bài toán 7.** *Cho $a, b, c$ là các số dương. Chứng minh rằng:*
$$\frac{5b^3 - a^3}{ab + 3b^2} + \frac{5c^3 - b^3}{bc + 3c^2} + \frac{5a^3 - c^3}{ca + 3a^2} \le a + b + c.$$

**Lời giải.** Với hai số dương $a, b$, ta có:
$$a^3 + b^3 \ge ab(a + b) \Leftrightarrow b^3 - a^2 b - ab^2 \ge -a^3$$
$$\Leftrightarrow 6b^3 - a^2 b - ab^2 \ge 5b^3 - a^3$$
$$\Leftrightarrow (ab + 3b^2)(2b - a) \ge 5b^3 - a^3 \Leftrightarrow \frac{5b^3 - a^3}{ab + 3b^2} \le 2b - a.$$
Tương tự, ta cũng có:
$$\frac{5c^3 - b^3}{bc + 3c^2} \le 2c - b; \qquad \frac{5a^3 - c^3}{ca + 3a^2} \le 2a - c.$$
Do đó:
$$\frac{5b^3 - a^3}{ab + 3b^2} + \frac{5c^3 - b^3}{bc + 3c^2} + \frac{5a^3 - c^3}{ca + 3a^2} \le (2b - a) + (2c - b) + (2a - c) = a + b + c.$$

**Bài toán 8.** *Cho ba số dương $x, y, z$ thỏa mãn $xyz = 1$. Tìm giá trị lớn nhất của biểu thức:*
$$Q = \frac{1}{x^3(y^3 + z^3) + 1} + \frac{1}{y^3(z^3 + x^3) + 1} + \frac{1}{z^3(x^3 + y^3) + 1}.$$

**Hướng dẫn.** Vì $xyz = 1$ nên $x = \frac{1}{yz}, y = \frac{1}{zx}, z = \frac{1}{xy}$. Do đó:
$$Q = \frac{1}{\frac{1}{(yz)^3}(y^3 + z^3) + 1} + \frac{1}{\frac{1}{(zx)^3}(z^3 + x^3) + 1} + \frac{1}{\frac{1}{(xy)^3}(x^3 + y^3) + 1}$$
$$= \frac{1}{\frac{1}{z^3} + \frac{1}{y^3} + 1} + \frac{1}{\frac{1}{x^3} + \frac{1}{z^3} + 1} + \frac{1}{\frac{1}{y^3} + \frac{1}{x^3} + 1}.$$
Đặt $a = \frac{1}{x}, b = \frac{1}{y}, c = \frac{1}{z}$. Ta có: $a, b, c > 0$ và $abc = 1$. Khi đó:
$$Q = \frac{1}{a^3 + b^3 + 1} + \frac{1}{b^3 + c^3 + 1} + \frac{1}{c^3 + a^3 + 1}.$$
Theo kết quả Bài toán 3, ta dễ dàng suy ra $Q \le 1$.

Hơn nữa, với $x = y = z = 1$, ta có $xyz = 1$ và $Q = 1$. Vậy $\max Q = 1$ khi $x = y = z = 1$.

*Như vậy, khai thác và phát triển bài toán ban đầu là một việc làm không thể thiếu của người giáo viên. Trong quá trình giảng dạy (đặc biệt là công tác bồi dưỡng học sinh giỏi), chúng tôi thường quan tâm đến điều này. Vẫn biết rằng xung quanh bài toán $(*)$ còn nhiều vấn đề thú vị chưa được đề cập đến, nhưng trong khuôn khổ của bài viết và kiến thức giới hạn ở bậc THCS nên chúng tôi chỉ nêu vài ý tưởng như thế. Rất mong các bạn đồng nghiệp bổ sung thêm những ý tưởng khác, mới và xúc tích hơn nữa để chúng ta cùng nhau trao đổi, học hỏi. Xin trân trọng cảm ơn!*
