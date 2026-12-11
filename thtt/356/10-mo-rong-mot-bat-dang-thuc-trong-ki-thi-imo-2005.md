---
layout: thtt_article
title: "Mở rộng một bất đẳng thức trong kì thi IMO năm 2005"
slug: "10-mo-rong-mot-bat-dang-thuc-trong-ki-thi-imo-2005"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Phan Thành Nam (Sinh viên khoa Toán – Tin ĐHKHTN TP. Hồ Chí Minh)"
issue: 356
month: "02"
year: 2007
magazine_pages: "13–14"
pages: "13–14"
lang: vi
permalink: /thtt/356/10-mo-rong-mot-bat-dang-thuc-trong-ki-thi-imo-2005/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/356/photos/banner-tim-hieu-sau.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm toán học sơ cấp">
</figure>

Bài viết *AROUND AN INEQUALITY FROM THE 46th* của tác giả Nairi Sedrakyan (đăng trên THTT số 345, tháng 3-2006) đã đưa ra và chứng minh một kết quả tổng quát bài số 3 trong kì thi IMO lần thứ 46, năm 2005:

**Bài toán 1.** *Cho $x, y, z$ là các số thực dương và $xyz \ge 1$, khi đó ta có bất đẳng thức (BĐT)*

$$\frac{x^\alpha - x}{x^\alpha + y + z} + \frac{y^\alpha - y}{y^\alpha + x + z} + \frac{z^\alpha - z}{z^\alpha + x + y} \ge 0$$

*với $1 \le \alpha \le 3$.* (Bài 3 kì thi IMO năm 2005 là BĐT trên trong trường hợp $\alpha = \dfrac{5}{2}$).

Cuối bài viết đó có nêu dự đoán rằng BĐT trên đúng với mọi $\alpha \ge 1$ và đưa ra thêm chứng minh cho trường hợp $\alpha = 4$ để "củng cố" dự đoán đó. Trong bài viết này, chúng tôi sẽ chứng minh BĐT đó đúng với mọi $\alpha \ge 1$ trong một điều kiện yếu hơn. Chúng ta đến với:

**Bài toán 2.** *Cho $x, y, z$ là các số thực dương và $xy + yz + zx \ge 3$, khi đó*

$$\frac{x^\alpha - x}{x^\alpha + y + z} + \frac{y^\alpha - y}{y^\alpha + x + z} + \frac{z^\alpha - z}{z^\alpha + x + y} \ge 0$$

*với mọi $\alpha \ge 1$.*

**Lời giải.** Ta cần kết quả cơ bản sau:

**Bổ đề.** *Cho $x, y, z$ là các số thực dương, $x + y + z \ge 3$, khi đó với mọi $\beta > 1 > \lambda > 0$ thì*

$$x^\beta + y^\beta + z^\beta \ge x + y + z \ge x^\lambda + y^\lambda + z^\lambda.$$

*Chứng minh.* Xét hàm $f(t) = t^\beta$ trên $(0; +\infty)$. Ta có $f''(t) = \beta(\beta - 1)t^{\beta - 2} > 0$ với mọi $t > 0$. Vậy hàm $f$ lồi ngặt trên $(0; +\infty)$. Do đó, áp dụng bất đẳng thức Jensen cho hàm $f$, ta có

$$f(x) + f(y) + f(z) \ge 3f\left(\frac{x + y + z}{3}\right) \ge x + y + z.$$

Vậy BĐT bên trái chứng minh xong. Bây giờ ta chứng minh BĐT bên phải. Nếu $x^\lambda + y^\lambda + z^\lambda < 3$ thì BĐT hiển nhiên đúng, vì $x + y + z \ge 3$. Ngược lại, nếu $x^\lambda + y^\lambda + z^\lambda \ge 3$ thì áp dụng BĐT bên trái, ta có

$$x + y + z = (x^\lambda)^{\frac{1}{\lambda}} + (y^\lambda)^{\frac{1}{\lambda}} + (z^\lambda)^{\frac{1}{\lambda}} \ge x^\lambda + y^\lambda + z^\lambda.$$

(Cũng có thể nhận xét hàm $g(t) = t^\lambda$ lõm trên $(0; +\infty)$, để suy ra BĐT $x + y + z \ge x^\lambda + y^\lambda + z^\lambda$). Vậy bổ đề chứng minh xong. Các dấu đẳng thức xảy ra khi và chỉ khi $x = y = z = 1$.

Trở lại bài toán 2. Ta sẽ chứng minh quy nạp theo $m$ kết quả sau đây:

> "Bài toán 2 đúng với mọi $\alpha \in [1; m]$, với mọi số nguyên $m \ge 1$ $(*)$ (và điều đó có nghĩa là bài toán 2 đúng với mọi $\alpha \ge 1$)."

**Bước 1.** Xét khi $m = 2$, nghĩa là $1 \le \alpha \le 2$. Trường hợp này ta sử dụng ý tưởng trong bài viết của tác giả Nairi Sedrakyan, ta có

$$\frac{x^\alpha - x}{x^\alpha + y + z} \ge \frac{x - x^{2 - \alpha}}{x + y + z}.$$

Do đó chỉ cần chứng minh $x + y + z \ge x^{2 - \alpha} + y^{2 - \alpha} + z^{2 - \alpha}$.

Để ý $(x + y + z)^2 \ge 3(xy + yz + zx) \ge 9$ nên $x + y + z \ge 3$. Nếu $\alpha = 1$ hoặc $\alpha = 2$ thì vấn đề là đơn giản, còn nếu $1 < \alpha < 2$ thì áp dụng bổ đề với $x + y + z \ge 3$ và $0 < 2 - \alpha < 1$, ta có điều phải chứng minh.

**Bước 2.** Giả sử $(*)$ đúng với $m$ ($m \ge 2$), ta sẽ chứng minh $(*)$ đúng với $m + 1$. Thật vậy, xét $\alpha \in [m; m + 1]$, ta có

$$\frac{x^\alpha - x}{x^\alpha + y + z} \ge \frac{x^{\alpha - 1} - 1}{x^{\alpha - 1} + y + z}$$

(BĐT trên tương đương với $(x - 1)(x^{\alpha - 1} - 1) \ge 0$). Do đó chỉ cần chứng minh

$$\frac{x^{\alpha - 1} - 1}{x^{\alpha - 1} + y + z} + \frac{y^{\alpha - 1} - 1}{y^{\alpha - 1} + x + z} + \frac{z^{\alpha - 1} - 1}{z^{\alpha - 1} + x + y} \ge 0. \qquad (1)$$

Áp dụng giả thiết quy nạp với $\alpha - 1 \in [1; m]$, ta có

$$\frac{x^{\alpha - 1} - x}{x^{\alpha - 1} + y + z} + \frac{y^{\alpha - 1} - y}{y^{\alpha - 1} + x + z} + \frac{z^{\alpha - 1} - z}{z^{\alpha - 1} + x + y} \ge 0 \implies \frac{1}{x^{\alpha - 1} + y + z} + \frac{1}{y^{\alpha - 1} + x + z} + \frac{1}{z^{\alpha - 1} + x + y} \le \frac{3}{x + y + z} \le 1. \qquad (2)$$

Mặt khác, áp dụng BĐT $\sum_{i=1}^{n}\dfrac{a_i^2}{b_i} \ge \dfrac{\left(\sum_{i=1}^{n} a_i\right)^2}{\sum_{i=1}^{n} b_i}$, ta có

$$\frac{x^{\alpha - 1}}{x^{\alpha - 1} + y + z} + \frac{y^{\alpha - 1}}{y^{\alpha - 1} + x + z} + \frac{z^{\alpha - 1}}{z^{\alpha - 1} + x + y} = \frac{x^\alpha}{x^\alpha + x(y + z)} + \frac{y^\alpha}{y^\alpha + y(x + z)} + \frac{z^\alpha}{z^\alpha + z(x + y)}$$

$$\ge \frac{\left(x^{\frac{\alpha}{2}} + y^{\frac{\alpha}{2}} + z^{\frac{\alpha}{2}}\right)^2}{x^\alpha + y^\alpha + z^\alpha + 2(xy + yz + zx)} \ge 1 \qquad (3)$$

(vì theo bổ đề trên thì $(xy)^{\frac{\alpha}{2}} + (yz)^{\frac{\alpha}{2}} + (zx)^{\frac{\alpha}{2}} \ge xy + yz + zx$).

Từ (2) và (3) ta suy ra (1), và bài toán 2 giải quyết xong! Đẳng thức xảy ra khi và chỉ khi $\alpha = 1$ hoặc $x = y = z = 1$. Với ý tưởng này, các bạn cũng có thể dễ dàng phát biểu và chứng minh bài toán cho $n$ số.

Để kết thúc, chúng tôi xin nêu thêm một số vấn đề xung quanh bài toán này. Trong bài báo đã dẫn, tác giả Nairi Sedrakyan cũng đã chứng minh khi $\alpha \in [-2; 1]$ thì BĐT ở bài toán 1 đổi chiều. Do đó, một cách tự nhiên, ta hi vọng bất đẳng thức đó cũng đúng với mọi $\alpha \le 1$. Rất tiếc là điều này không đúng, ngay cả với giả thiết $xyz = 1$. Một phản thí dụ là $\alpha = -5$, $x = y = 0{,}9$ và $z = \dfrac{1}{x^2}$.

Một hướng mở rộng khác là liệu BĐT trong bài toán 2 có còn đúng khi thay giả thiết $xy + yz + zx \ge 3$ bởi giả thiết *yếu hơn* $x + y + z \ge 3$. Chúng tôi nghĩ rằng điều này đúng, và đã chứng minh được với một số trường hợp $\alpha$ cụ thể. Tuy nhiên, trường hợp tổng quát $\alpha \ge 1$ vẫn là một bài toán khó, mặc dù ta dễ dàng chứng minh khi $0 \le \alpha \le 1$ thì bất đẳng thức đổi chiều. Mong được trao đổi thêm với các bạn.
