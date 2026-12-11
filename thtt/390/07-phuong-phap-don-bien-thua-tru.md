---
layout: thtt_article
title: "Phương pháp dồn biến \"Thừa – Trừ\""
slug: "07-phuong-phap-don-bien-thua-tru"
section: "Phương pháp giải toán"
author: "Võ Quốc Bá Cẩn (SV ĐH Y Dược Cần Thơ)"
issue: 390
month: "12"
year: 2009
magazine_pages: "10–12"
pages: "10–12"
lang: vi
permalink: /thtt/390/07-phuong-phap-don-bien-thua-tru/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/390/photos/banner-pp-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

*Trong bài viết nhỏ này, chúng tôi xin được chia sẻ cùng bạn đọc một cách dồn biến giúp chúng ta giải quyết được khá nhiều bài toán về bất đẳng thức (BĐT) ba biến (mảnh đất màu mỡ nhất của BĐT hiện nay). Phương pháp này đã giúp chúng tôi giải được khá nhiều bài toán khó mà một vài trong số đó đã từng là những bài toán mở. Chúng tôi xin được gọi đó là phương pháp "dồn biến thừa – trừ".*

### Thí dụ 1

*Giả sử $a, b, c$ là các số thực không âm thỏa mãn $a + b + c = 1$. Chứng minh rằng*

$$\frac{1}{\sqrt{a^2 + ab + b^2}} + \frac{1}{\sqrt{b^2 + bc + c^2}} + \frac{1}{\sqrt{c^2 + ca + a^2}} \ge 4 + \frac{2}{\sqrt{3}}.$$

**Lời giải.** Để ý rằng BĐT đã cho xảy ra đẳng thức tại $a = b = \dfrac{1}{2}, c = 0$ nên nếu dùng dồn biến để giải thì ý tưởng của ta là dồn biến về trung bình cộng. Giả sử $c = \min\{a, b, c\}$ và đặt vế trái của BĐT trên là $P(a; b; c)$. Ta sẽ chứng minh

$$P(a; b; c) \ge P\left(\frac{a + b}{2}; \frac{a + b}{2}; c\right) \ge 4 + \frac{2}{\sqrt{3}}.$$

Chúng ta biết rằng

$$\frac{1}{\sqrt{b^2 + bc + c^2}} + \frac{1}{\sqrt{c^2 + ca + a^2}} \ge \frac{2\sqrt{2}}{\sqrt{a^2 + b^2 + ac + bc + 2c^2}} \qquad (*)$$

và việc tách bình phương từ

$$\frac{2\sqrt{2}}{\sqrt{a^2 + b^2 + ac + bc + 2c^2}} - \frac{2}{\sqrt{\left(\dfrac{a + b}{2}\right)^2 + \dfrac{c(a + b)}{2} + c^2}}$$

là dễ dàng (chỉ cần một bước trục căn là xong), nên ta nghĩ rằng việc dùng BĐT $(*)$ chắc sẽ có ích cho việc dồn biến của ta. Nhưng tiếc rằng, BĐT $(*)$ không đủ mạnh để thực hiện nhiệm vụ này, vì vậy ý tưởng của ta sẽ là thiết lập một đánh giá chặt hơn rất nhiều để sử dụng:

$$\frac{1}{\sqrt{a^2 + ac + c^2}} + \frac{1}{\sqrt{b^2 + bc + c^2}} \ge \frac{2\sqrt{2}}{\sqrt{a^2 + b^2 + ac + bc + 2c^2 - k(a - b)^2}},$$

tương đương với

$$2\left(\frac{1}{a^2 + ac + c^2} + \frac{1}{b^2 + bc + c^2} - \frac{4}{a^2 + b^2 + ac + bc + 2c^2 - k(a - b)^2}\right) \ge \left(\frac{1}{\sqrt{a^2 + ac + c^2}} - \frac{1}{\sqrt{b^2 + bc + c^2}}\right)^2.$$

BĐT này có thể được thu gọn thành

$$\frac{2(a - b)^2\bigl((a + b + c)^2 - k(a^2 + b^2 + 2c^2 + ac + bc)\bigr)}{(a^2 + ac + c^2)(b^2 + bc + c^2)(a^2 + b^2 + ac + bc + 2c^2 - k(a - b)^2)} \ge \frac{(a - b)^2(a + b + c)^2}{(a^2 + ac + c^2)(b^2 + bc + c^2)\left(\sqrt{a^2 + ac + c^2} + \sqrt{b^2 + bc + c^2}\right)^2}$$

hay là

$$\frac{2\bigl((a + b + c)^2 - k(a^2 + b^2 + 2c^2 + ac + bc)\bigr)}{(a^2 + ac + c^2)(b^2 + bc + c^2)(a^2 + b^2 + ac + bc + 2c^2 - k(a - b)^2)} \ge \frac{(a + b + c)^2}{(a^2 + ac + c^2)(b^2 + bc + c^2)\left(\sqrt{a^2 + ac + c^2} + \sqrt{b^2 + bc + c^2}\right)^2}.$$

Cho $a = b = c$ tìm được $k \le \dfrac{9}{8}$. Cho $k = 1$, BĐT trên trở thành

$$\frac{2(2ab + ac + bc - c^2)}{(a^2 + ac + c^2)(b^2 + bc + c^2)(2ab + ac + bc + 2c^2)} \ge \frac{(a + b + c)^2}{(a^2 + ac + c^2)(b^2 + bc + c^2)\left(\sqrt{a^2 + ac + c^2} + \sqrt{b^2 + bc + c^2}\right)^2},$$

tương đương với

$$\frac{2(2ab + ac + bc - c^2)}{2ab + ac + bc + 2c^2} \ge \frac{(a + b + c)^2}{\left(\sqrt{a^2 + ac + c^2} + \sqrt{b^2 + bc + c^2}\right)^2}.$$

Ta đánh giá được $\dfrac{2(2ab + ac + bc - c^2)}{2ab + ac + bc + 2c^2} \ge 1$ và $\sqrt{a^2 + ac + c^2} + \sqrt{b^2 + bc + c^2} \ge a + b + c$ nên BĐT trên hiển nhiên đúng. Như vậy, ta đã thiết lập được BĐT

$$\frac{1}{\sqrt{b^2 + bc + c^2}} + \frac{1}{\sqrt{c^2 + ca + a^2}} \ge \frac{2\sqrt{2}}{\sqrt{2ab + ac + bc + 2c^2}}.$$

Ta đi đến việc chứng minh

$$\frac{1}{\sqrt{a^2 + ab + b^2}} + \frac{2\sqrt{2}}{\sqrt{2ab + ac + bc + 2c^2}} \ge \frac{1}{\sqrt{\dfrac{3(a + b)^2}{4}}} + \frac{2\sqrt{2}}{\sqrt{\dfrac{(a + b)^2}{2} + ac + bc + 2c^2}}$$

để hoàn thành bước dồn biến. Đặt $t = ab \le \dfrac{(a + b)^2}{4}$ và xét hàm số $f(t) = \dfrac{1}{\sqrt{(1 - c)^2 - t}} + \dfrac{2\sqrt{2}}{\sqrt{2t + c + c^2}}$, ta dễ thấy

$$f'(t) = \frac{1}{2\bigl((1 - c)^2 - t\bigr)^{3/2}} - \frac{2\sqrt{2}}{(2t + c + c^2)^{3/2}} < 0$$

bởi vì ta có $2\bigl((1 - c)^2 - t\bigr) - (2t + c + c^2) = 2(a^2 + ab + b^2) - (2ab + ac + bc + 2c^2) \ge 0$ và $\dfrac{1}{2} - \dfrac{2\sqrt{2}}{2^{3/2}} < 0$. Điều này chứng tỏ rằng $f(t)$ là hàm nghịch biến, chúng ta thu được $f(t) \ge f\left(\dfrac{(a + b)^2}{4}\right)$. Bước dồn biến đã được hoàn tất, tức là có

$$P(a; b; c) \ge P\left(\frac{a + b}{2}; \frac{a + b}{2}; c\right).$$

Việc còn lại của ta là chứng minh $P\left(\dfrac{a + b}{2}; \dfrac{a + b}{2}; c\right) \ge 4 + \dfrac{2}{\sqrt{3}}$, một công việc khá nhẹ nhàng với phép chọn tham số trong BĐT AM – GM, xin được dành lại cho bạn đọc phần này. $\square$

### Thí dụ 2

*Cho các số dương $a, b, c$ thỏa mãn $a + b + c = 3$. Chứng minh rằng*

$$\frac{1}{5(a^2 + b^2) + 8} + \frac{1}{5(b^2 + c^2) + 8} + \frac{1}{5(c^2 + a^2) + 8} \le \frac{1}{6}.$$

**Lời giải.** Để ý rằng BĐT trên trở thành đẳng thức chẳng hạn khi $a = b = c = 1$ hoặc $a = \dfrac{13}{5}, b = c = \dfrac{1}{5}$ nên ý tưởng của ta sẽ là dồn biến về trung bình cộng (dựa trên giả thiết của bài toán).

Giả sử $a \ge b \ge c$, đặt $k = \dfrac{8}{5}$ và $P(a; b; c) = \dfrac{1}{a^2 + b^2 + k} + \dfrac{1}{b^2 + c^2 + k} + \dfrac{1}{c^2 + a^2 + k}$, ta phải chứng minh

$$P(a; b; c) \le P\left(a; \frac{b + c}{2}; \frac{b + c}{2}\right) \le \frac{3}{k + 2}.$$

Để chứng minh nó, ta sẽ sử dụng ý tưởng sau: Tìm $m$ nhỏ nhất để BĐT sau đúng

$$\frac{1}{a^2 + b^2 + k} + \frac{1}{a^2 + c^2 + k} \le \frac{4}{2a^2 + b^2 + c^2 + 2k - m(b - c)^2}.$$

Nhân cả hai vế của BĐT này với $(a^2 + b^2 + k) + (a^2 + c^2 + k)$ và sử dụng đẳng thức quen thuộc $(x + y)\left(\dfrac{1}{x} + \dfrac{1}{y}\right) - 4 = \dfrac{(x - y)^2}{xy}$, ta có thể viết lại BĐT trên như sau

$$\frac{(b^2 - c^2)^2}{(a^2 + b^2 + k)(a^2 + c^2 + k)} \le \frac{4m(b - c)^2}{2a^2 + b^2 + c^2 + 2k - m(b - c)^2},$$

tương đương với

$$\frac{(b + c)^2}{(a^2 + b^2 + k)(a^2 + c^2 + k)} \le \frac{4m}{2a^2 + b^2 + c^2 + 2k - m(b - c)^2}.$$

Cho $a = b = c = 1$, tìm được $m \ge \dfrac{2}{k + 2}$. Như vậy, ta sẽ thử chứng minh bất đẳng thức sau

$$\frac{(b + c)^2}{(a^2 + b^2 + k)(a^2 + c^2 + k)} \le \frac{8}{(k + 2)\left(2a^2 + b^2 + c^2 + 2k - \dfrac{2}{k + 2}(b - c)^2\right)}.$$

Ta có $2a^2 + b^2 + c^2 + 2k - \dfrac{2}{k + 2}(b - c)^2 \le 2a^2 + b^2 + c^2 + 2k \le 2(a^2 + b^2 + k)$, và

$$4(a^2 + c^2 + k) - (k + 2)(b + c)^2 \ge 4(b^2 + c^2) + k(b + c)^2 - (k + 2)(b + c)^2 = 4(b^2 + c^2) - 2(b + c)^2 = 2(b - c)^2 \ge 0$$

nên BĐT trên hiển nhiên đúng. Do đó, ta có

$$\frac{1}{a^2 + b^2 + k} + \frac{1}{a^2 + c^2 + k} \le \frac{4}{2a^2 + b^2 + c^2 + 2k - \dfrac{2}{k + 2}(b - c)^2}.$$

Để hoàn tất bước dồn biến, ta phải chứng minh

$$\frac{1}{b^2 + c^2 + k} + \frac{4}{2a^2 + b^2 + c^2 + 2k - \dfrac{2}{k + 2}(b - c)^2} \le \frac{1}{\dfrac{(b + c)^2}{2} + k} + \frac{4}{2a^2 + \dfrac{(b + c)^2}{2} + 2k},$$

tương đương với

$$\frac{(b - c)^2}{(b^2 + c^2 + k)\bigl((b + c)^2 + 2k\bigr)} \ge \frac{2(2 - k)(b - c)^2}{(k + 2)\left(2a^2 + b^2 + c^2 + 2k - \dfrac{2}{k + 2}(b - c)^2\right)\left(2a^2 + \dfrac{(b + c)^2}{2} + 2k\right)},$$

hay là

$$\frac{\left(2a^2 + b^2 + c^2 + 2k - \dfrac{2}{k + 2}(b - c)^2\right)\left(2a^2 + \dfrac{(b + c)^2}{2} + 2k\right)}{(b^2 + c^2 + k)\bigl((b + c)^2 + 2k\bigr)} \ge \frac{2(2 - k)}{k + 2}.$$

Ta có

$$2a^2 + b^2 + c^2 + 2k - \frac{2}{k + 2}(b - c)^2 - \bigl((b + c)^2 + 2k\bigr) = 2a^2 - 2bc - \frac{2}{k + 2}(b - c)^2 \ge 2b^2 - 2bc - (b - c)^2 = b^2 - c^2 \ge 0,$$

và

$$2a^2 + \frac{(b + c)^2}{2} + 2k - 2(b^2 + c^2 + k) = 2(a^2 - b^2) + \left(\frac{(b + c)^2}{2} - 2c^2\right) \ge 0,$$

nên $\text{VT} \ge 2 = \dfrac{2(2 - k)}{k + 2} + \dfrac{4k}{k + 2} \ge \dfrac{2(2 - k)}{k + 2} = \text{VP}$.

Phép dồn biến được hoàn tất. Và việc còn lại của ta chỉ là chứng minh $P(3 - 2t; t; t) \le \dfrac{3}{k + 2}$ với $t = \dfrac{b + c}{2}$ và $k = \dfrac{8}{5}$. Bằng cách khai triển và biến đổi tương đương, ta thấy BĐT này tương đương với

$$\frac{25(5t - 1)^2(t - 1)^2}{6(5t^2 + 4)(25t^2 - 60t + 53)} \ge 0 \quad (\text{đúng}).$$

Bài toán được chứng minh xong. $\square$

*Nhận xét 1.* Qua lời giải này, ta có thể thấy tập hợp tất cả các giá trị của $k$ để bất đẳng thức $\dfrac{1}{a^2 + b^2 + k} + \dfrac{1}{b^2 + c^2 + k} + \dfrac{1}{c^2 + a^2 + k} \le \dfrac{3}{k + 2}$ đúng với $a, b, c > 0$, $a + b + c = 3$ là $k \ge \dfrac{8}{5}$. Ngoài ra, trường hợp $k = 2$ chính là bài toán thi chọn đội tuyển Iran năm 2009.

*(Kì sau đăng tiếp)*
