---
layout: thtt_article
title: "Trăn trở với mỗi bài toán"
slug: 01-tran-tro-voi-moi-bai-toan
section: "Dành cho Trung học Cơ sở"
author: "Nguyễn Duy Liên (GV THPT chuyên Vĩnh Phúc)"
issue: 489
month: "03"
year: 2018
magazine_pages: "1, tiếp tr. 6"
pages: [3, 8]
lang: vi
permalink: /thtt/489/01-tran-tro-voi-moi-bai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/489/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Hãy *"suy nghĩ và trăn trở"* với mỗi bài toán mà bạn gặp, khi đó bạn sẽ đạt được thành quả lớn hơn nhiều so với việc bạn chỉ là *"thợ giải toán"*. Dưới đây, ta sẽ bắt đầu từ một bài toán trong đề thi chọn học sinh giỏi lớp 9 tỉnh Phú Thọ năm học 2012 – 2013.

### Bài toán 1
Cho $a, b, c$ là các số thực dương. Chứng minh rằng:

$$P = \frac{ab}{a + 3b + 2c} + \frac{bc}{b + 3c + 2a} + \frac{ca}{c + 3a + 2b} \le \frac{a + b + c}{6}.$$

**Lời giải.** Dự đoán dấu bằng xảy ra khi $a = b = c$, ta tách mẫu để $a + c = b + c = 2b, \dots$

Áp dụng BĐT Schwarz ta có:

$$\frac{9ab}{a + 3b + 2c} = \frac{ab(1 + 1 + 1)^2}{(a + c) + (b + c) + 2b} \le ab\left(\frac{1}{a + c} + \frac{1}{b + c} + \frac{1}{2b}\right) = \left(\frac{ab}{a + c} + \frac{ab}{b + c} + \frac{a}{2}\right). \quad (1)$$

Tương tự:

$$\frac{9bc}{b + 3c + 2a} = \frac{bc(1 + 1 + 1)^2}{(a + b) + (c + a) + 2c} \le \frac{bc}{a + b} + \frac{bc}{c + a} + \frac{b}{2}, \quad (2)$$

$$\frac{9ca}{c + 3a + 2b} = \frac{ca(1 + 1 + 1)^2}{(b + c) + (a + b) + 2a} \le \frac{ca}{b + c} + \frac{ca}{b + a} + \frac{c}{2}. \quad (3)$$

Từ $(1), (2), (3)$ suy ra:

$$\frac{9ab}{a + 3b + 2c} + \frac{9bc}{b + 3c + 2a} + \frac{9ca}{c + 3a + 2b} \le \frac{ac + bc}{a + b} + \frac{ab + ac}{b + c} + \frac{ab + bc}{a + c} + \frac{a + b + c}{2}$$

$$\Leftrightarrow \frac{ab}{a + 3b + 2c} + \frac{bc}{b + 3c + 2a} + \frac{ca}{c + 3a + 2b} \le \frac{a + b + c}{6}.$$

Dấu bằng xảy ra khi $a = b = c$. $\square$

### Bài toán 1.1
Cho $a, b, c$ là các số thực dương. Chứng minh rằng:

$$\frac{ab}{3a + 4b + 2c} + \frac{bc}{3b + 4c + 2a} + \frac{ca}{3c + 4a + 2b} \le \frac{a + b + c}{9}.$$

**Gợi ý:** Định hướng tương tự Bài toán 1, tách mẫu số để $a + b + c = a + b + b = a + 2b \dots$

### Bài toán 1.2 *(HSG lớp 12, Vĩnh Phúc, 2014)*
Cho $a, b, c$ là các số thực dương. Chứng minh rằng:

$$\frac{ab}{5a + 6b + 7c} + \frac{bc}{5b + 6c + 7a} + \frac{ca}{5c + 6a + 7b} \le \frac{a + b + c}{18}.$$

**Gợi ý:** Định hướng tương tự Bài toán 1, tách khéo mẫu số để $\dfrac{7}{2}(b + c) = \dfrac{7}{2}(a + c) = \dfrac{1}{2}(3a + 5b) \dots$

### Bài toán 1.3
Cho $a, b, c$ là các số thực dương. Chứng minh rằng:

$$\frac{ab}{\sqrt{5}a + \sqrt{6}b + \sqrt{7}c} + \frac{bc}{\sqrt{5}b + \sqrt{6}c + \sqrt{7}a} + \frac{ca}{\sqrt{5}c + \sqrt{6}a + \sqrt{7}b} \le \frac{a + b + c}{\sqrt{5} + \sqrt{6} + \sqrt{7}}.$$

Bạn tách mẫu số nào đây?

### Bài toán 2
Cho $a, b, c, m, n, p$ là các số thực dương thỏa mãn $m > \dfrac{p}{2}$, $n > \dfrac{p}{2}$. Chứng minh rằng:

$$\frac{ab}{ma + nb + pc} + \frac{bc}{mb + nc + pa} + \frac{ca}{mc + na + pb} \le \frac{a + b + c}{m + n + p}.$$

**Lời giải.** Áp dụng bất đẳng thức Cauchy-Schwarz ta có:

$$\frac{ab(m + n + p)^2}{ma + nb + pc} = ab \cdot \frac{\left[\left(m - \dfrac{p}{2}\right) + \left(n - \dfrac{p}{2}\right) + p + p\right]^2}{\left(m - \dfrac{p}{2}\right)a + \left(n - \dfrac{p}{2}\right)b + \dfrac{p}{2}(c + a) + \dfrac{p}{2}(b + c)}$$

$$\le ab\left(\frac{m - \dfrac{p}{2}}{a} + \frac{n - \dfrac{p}{2}}{b} + \frac{2p}{c + a} + \frac{2p}{b + c}\right) = \left(m - \frac{p}{2}\right)b + \left(n - \frac{p}{2}\right)a + \frac{2pab}{c + a} + \frac{2pab}{b + c}. \quad (1)$$

Tương tự ta có:

$$\frac{bc(m + n + p)^2}{mb + nc + pa} \le \left(m - \frac{p}{2}\right)c + \left(n - \frac{p}{2}\right)b + \frac{2pbc}{a + b} + \frac{2pbc}{c + a}, \quad (2)$$

$$\frac{ca(m + n + p)^2}{mc + na + pb} \le \left(m - \frac{p}{2}\right)a + \left(n - \frac{p}{2}\right)c + \frac{2pca}{b + c} + \frac{2pca}{a + b}. \quad (3)$$

Từ $(1), (2), (3)$ suy ra:

$$(m + n + p)^2\left(\frac{ab}{ma + nb + pc} + \frac{bc}{mb + nc + pa} + \frac{ca}{mc + na + pb}\right)$$

$$\le \left(m - \frac{p}{2}\right)(a + b + c) + \left(n - \frac{p}{2}\right)(a + b + c) + 2p(a + b + c) = (m + n + p)(a + b + c).$$

Suy ra:

$$\frac{ab}{ma + nb + pc} + \frac{bc}{mb + nc + pa} + \frac{ca}{mc + na + pb} \le \frac{a + b + c}{m + n + p}.$$

Dấu bằng xảy ra khi và chỉ khi $a = b = c$. $\square$

Rõ ràng Bài toán 2 là một bài toán tổng quát của các Bài toán 1 với bộ số $a, b, c, m, n, p$ là các số thực dương thỏa mãn $m > \dfrac{p}{2}, n > \dfrac{p}{2}$. Lời giải bài toán thật là thú vị. Từ đây bạn có thể sáng tạo được vô số bài toán BĐT dạng như trên với bộ số thực dương $a, b, c, m, n, p$ với $m > \dfrac{p}{2}, n > \dfrac{p}{2}$ tùy ý. Mong các bạn góp ý vào bài viết nhỏ này để bài viết được hoàn thiện tốt hơn. Xin cảm ơn.
