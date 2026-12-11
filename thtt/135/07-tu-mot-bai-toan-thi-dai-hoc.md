---
layout: thtt_article
title: "Từ một bài toán thi đại học"
slug: "07-tu-mot-bai-toan-thi-dai-hoc"
section: "Trao đổi với bạn đọc"
author: "Lê Thị Bình Thái"
issue: 135
month: "1–2"
year: 1984
magazine_pages: "15–16"
lang: vi
permalink: /thtt/135/07-tu-mot-bai-toan-thi-dai-hoc/
---

Trong đề toán thi vào Đại học ở các tỉnh phía Nam tháng 7 năm 1982 có câu:

*Chứng minh rằng với mọi giá trị $m$, phương trình $\cos x + m\cos 2x = 0$ luôn có nghiệm.*

Đây là một bài toán khá đơn giản, tuy nhiên nhiều học sinh của trường chúng tôi khi dự thi đã đưa ra những cách giải quá cầu kỳ. Chẳng hạn:

## Cách thứ nhất

Biến đổi phương trình đã cho trở thành

$$2m\cos^2 x + \cos x - m = 0. \qquad (1)$$

Khi $m = 0$ thì $(1) \iff \cos x = 0 \implies x = (2k + 1)\dfrac{\pi}{2}$.

Khi $m \ne 0$ ta chứng minh phương trình $(1)$ cũng luôn có nghiệm. Thật vậy, đặt $X = \cos x$ với điều kiện $|X| \le 1$:

$$(1) \iff 2mX^2 + X - m = 0. \qquad (2)$$

Ta có $\Delta = 1 + 8m^2 > 0$. Suy ra phương trình $(2)$ có $2$ nghiệm phân biệt. Bây giờ ta chứng minh có ít nhất một nghiệm thỏa mãn $|X| \le 1$ thì bài toán sẽ được giải quyết xong. Thật vậy, ta có $X_1 X_2 = -1/2$ ($X_1, X_2$ là $2$ nghiệm của $(2)$), suy ra $|X_1 \cdot X_2| = 1/2$, nên:

- hoặc $|X_1| \le 1$,
- hoặc $|X_2| \le 1$,
- hoặc $|X_1| \le 1$ và $|X_2| \le 1$.

Từ đây ta có thể kết luận rằng phương trình đã cho luôn có nghiệm với mọi giá trị của $m$.

*Nhận xét:* Đa số những học sinh của trường chúng tôi đã giải theo cách này, có một số em đã giải theo cách thứ hai sau đây.

## Cách thứ hai

Nhận thấy $m = 0$ phương trình đã cho có nghiệm $\cos x = 0 \implies x = (2k + 1)\dfrac{\pi}{2}$.

Ta chứng minh khi $m \ne 0$ ứng với $\cos x \ne 0$ thì phương trình đã cho cũng luôn có nghiệm. Thật vậy, từ phương trình đã cho ta có thể viết thành:

$$m\cos 2x = -\cos x \iff m(2\cos^2 x - 1) = -\cos x \iff \frac{2\cos^2 x - 1}{\cos x} = -\frac{1}{m}$$

(do $m \ne 0$ và $\cos x \ne 0$). Đặt $X = \cos x$, điều kiện $|X| \le 1$, thì:

$$\frac{2X^2 - 1}{X} = -\frac{1}{m}. \qquad (3)$$

Nhận thấy rằng số nghiệm của phương trình $(3)$ phụ thuộc vào số giao điểm của đường thẳng $Y = -1/m$ và phần đường cong $Y = (2X^2 - 1)/X$ được giới hạn bởi hai đường thẳng $X = -1$ và $X = 1$. Đồ thị vẽ trên mặt phẳng tọa độ $OXY$ sẽ minh họa điều đó.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/135/figures/fig-07-h1.svg' | relative_url }}" alt="Đồ thị hàm số Y = (2X^2 - 1)/X trên [-1, 1] và đường thẳng Y = -1/m">
</figure>

Đường cong $Y = (2X^2 - 1)/X$ có tiệm cận đứng là $X = 0$, tiệm cận xiên $Y = 2X$, xác định $\forall X \ne 0$. Có đạo hàm cấp $1$: $Y' = 2 + \dfrac{1}{X^2} > 0$. Cắt trục hoành tại $(-\sqrt{2}/2,\, 0)$ và $(\sqrt{2}/2,\, 0)$.

Như vậy với mọi $m \ne 0$ thì đường thẳng $Y = -1/m$ luôn cắt đồ thị $Y = (2X^2 - 1)/X$ ($|X| \le 1$). Suy ra phương trình đã cho luôn có nghiệm $\forall m$.

*Nhận xét:* Đây là một cách giải khá dông dài, học sinh đã sử dụng quá phí kiến thức đồ thị. Đối với bài toán này học sinh chỉ cần nhớ đến tính chất của hàm số liên tục thì bài toán sẽ được giải quyết khá đẹp.

## Cách thứ ba

Đặt $f(x) = \cos x + m\cos 2x$. Ta có:

$$f\left(\frac{\pi}{4}\right) = \frac{\sqrt{2}}{2}, \qquad f\left(-\frac{\pi}{4}\right) = \frac{\sqrt{2}}{2}\ \text{(hoặc xét } f\left(\frac{3\pi}{4}\right) = -\frac{\sqrt{2}}{2}\text{)}.$$

*(Chú thích của biên tập: bản in gốc ghi $f(\pi/4) = \sqrt{2}/2,\ f(-\pi/4) = -\sqrt{2}/2$ do nhầm dấu của $\cos$; trên thực tế $\cos(-\pi/4) = \sqrt{2}/2$ nên cần chọn đoạn $[\pi/4,\, 3\pi/4]$ để có $f(\pi/4) = \sqrt{2}/2$ và $f(3\pi/4) = -\sqrt{2}/2$, khi đó $f(\pi/4)\cdot f(3\pi/4) = -1/2 < 0$.)*

Mặt khác hàm số $f(x)$ liên tục trên đoạn $[\pi/4,\, 3\pi/4]$ nên phải tồn tại ít nhất một điểm $x_0 \in (\pi/4,\, 3\pi/4)$ sao cho $f(x_0) = 0$. Tức là $x_0$ là một nghiệm của phương trình. Ta suy ra với mọi giá trị của $m$ thì phương trình luôn có nghiệm.

Qua bài viết này tôi muốn trao đổi với những học sinh chuẩn bị thi vào Đại học là: phải tìm tòi để tìm một cách tối ưu cho một bài toán.

*Lê Thị Bình Thái (Trường P.T.T.H. An Nhơn, Nghĩa Bình)*
