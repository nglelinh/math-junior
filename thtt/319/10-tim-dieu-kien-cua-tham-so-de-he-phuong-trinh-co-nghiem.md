---
layout: thtt_article
title: "Tìm điều kiện của tham số để hệ phương trình có nghiệm"
slug: "10-tim-dieu-kien-cua-tham-so-de-he-phuong-trinh-co-nghiem"
section: "Phương pháp giải toán"
author: "Huỳnh Duy Thủy (GV THPT Tăng Bạt Hổ, Hoài Nhơn, Bình Định)"
issue: 319
month: "01"
year: 2004
magazine_pages: "12–13, tiếp tr. 26"
pages: "12–13, tiếp tr. 26"
lang: vi
permalink: /thtt/319/10-tim-dieu-kien-cua-tham-so-de-he-phuong-trinh-co-nghiem/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/319/photos/banner-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Trong các bài toán về phương trình (PT), bất phương trình (BPT), hệ PT, hệ BPT ta gặp khá nhiều bài toán chứa tham số với yêu cầu: Tìm điều kiện (ĐK) đối với tham số để PT, hệ PT, BPT, hệ BPT đã cho thỏa mãn một điều kiện ràng buộc nào đó.

Trong số các cách giải bài toán trên việc *tìm điều kiện cần* cho tham số thỏa mãn ĐK ràng buộc nói trên là rất cần thiết. Thông thường các biểu thức giải tích có trong PT, hệ PT, BPT, hệ BPT ẩn dấu một tính chất nào đó. *Ta cần phát hiện và khai thác tính chất ấy để tìm ra mối quan hệ đặc biệt hoặc một ràng buộc đối với tham số, từ đó tìm ra điều kiện cần, đây là chìa khóa để giải quyết bài toán.*

Giải loại toán này thường qua bốn bước sau:
- Nhận xét về tính chất của nghiệm của PT, hệ PT, BPT, hệ BPT.
- Từ nhận xét trên và ĐK ràng buộc suy ra một điều kiện cần của tham số.
- Với giá trị tìm được của tham số cần chứng tỏ rằng PT, hệ PT, BPT, hệ BPT thỏa mãn ĐK ràng buộc.
- Kết luận.

Thông qua các bài toán cụ thể chúng tôi sẽ làm sáng tỏ việc khai thác các tính chất ẩn dấu chứa trong các biểu thức để giải một số bài toán hay thuộc dạng này.

**Bài toán 1.** *Cho PT: $4^x + 2 = m\cdot 2^x \sin\pi x$ $(1)$. Tìm giá trị của tham số $m$ để PT $(1)$ có nghiệm duy nhất.*

*Lời giải.*
- *Nhận xét.* PT $(1) \iff 2^x + 2^{1-x} = m\sin\pi x$ $(2)$. Nhận thấy PT $(2)$ có một tính chất đặc biệt: Nếu $x_0$ là nghiệm của PT thì $1 - x_0$ cũng là nghiệm của PT đó. Thật vậy nếu thay $x_0$ bởi $1 - x_0$ thì $\sin\pi(1 - x_0) = \sin(\pi - \pi x_0) = \sin\pi x_0$ nên PT $(2)$ vẫn có dạng như trước.
- Do đó điều kiện cần để PT $(1)$ có nghiệm duy nhất là $x_0 = 1 - x_0 \iff x_0 = \dfrac{1}{2}$. Thay $x_0 = \dfrac{1}{2}$ vào $(2)$ ta được $m = 2\sqrt{2}$.
- Với $m = 2\sqrt{2}$ thì PT $(2)$ trở thành:
$$2^x + 2^{1-x} = 2\sqrt{2}\sin\pi x \qquad (3)$$
Ta có $2^x + 2^{1-x} \ge 2\sqrt{2^x \cdot 2^{1-x}} = 2\sqrt{2}$. Mặt khác $2\sqrt{2}\sin\pi x \le 2\sqrt{2}$. Dấu đẳng thức xảy ra ở hai BĐT trên khi và chỉ khi:
$$\begin{cases} 2^x = 2^{1-x} \\ \sin\pi x = 1 \end{cases} \iff x = \frac{1}{2}.$$
Vậy PT $(3)$ có nghiệm duy nhất $x = \dfrac{1}{2}$.
- *Kết luận:* PT đã cho có nghiệm duy nhất khi và chỉ khi $m = 2\sqrt{2}$.

**Bài toán 2.** *Cho hệ phương trình*
$$\begin{cases} \sqrt{x} + \sqrt{1 - y} = a + 1, \\ \sqrt{1 - x} + \sqrt{y} = a + 1. \end{cases}$$
*Tìm giá trị của tham số $a$ để hệ phương trình có nghiệm duy nhất.*

*Lời giải.*
- *Nhận xét.* ĐK có nghĩa: $0 \le x \le 1$, $0 \le y \le 1$ $(*)$. Hệ PT có tính chất: Nếu $(x_0, y_0)$ là nghiệm của hệ thì $(1 - x_0, 1 - y_0)$ cũng là nghiệm của hệ đó. Do tính duy nhất nghiệm của hệ nên có:
$$\begin{cases} x_0 = 1 - x_0 \\ y_0 = 1 - y_0 \end{cases} \iff x_0 = y_0 = \frac{1}{2} \quad \text{thỏa mãn } (*).$$
- Thay $x_0 = y_0 = \dfrac{1}{2}$ vào hệ ta được $a = \sqrt{2} - 1$ (đây là ĐK cần để hệ đã cho có nghiệm duy nhất).
- Với $a = \sqrt{2} - 1$, hệ trên có dạng
$$\begin{cases} \sqrt{x} + \sqrt{1 - y} = \sqrt{2} \\ \sqrt{y} + \sqrt{1 - x} = \sqrt{2} \end{cases} \iff \begin{cases} \sqrt{x} + \sqrt{1 - y} = \sqrt{2} & (1) \\ \sqrt{x} + \sqrt{1 - x} + \sqrt{y} + \sqrt{1 - y} = 2\sqrt{2} & (2) \end{cases}$$
Theo BĐT Bu-nhi-a-cốp-xki: $\sqrt{x} + \sqrt{1 - x} \le \sqrt{2}$ và $\sqrt{y} + \sqrt{1 - y} \le \sqrt{2}$, từ đó $\sqrt{x} + \sqrt{1 - x} + \sqrt{y} + \sqrt{1 - y} \le 2\sqrt{2}$. Dấu đẳng thức xảy ra $\iff \begin{cases} x = 1 - x \\ y = 1 - y \end{cases} \iff x = y = \dfrac{1}{2}$ hay hệ $(1), (2)$ có nghiệm duy nhất $(x, y) = \left(\dfrac{1}{2}, \dfrac{1}{2}\right)$.
- *Kết luận:* Hệ đã cho ở đầu bài có nghiệm duy nhất khi và chỉ khi $a = \sqrt{2} - 1$.

**Bài toán 3.** *Cho hệ PT*
$$\begin{cases} z\cos(x - y) + (2 + xy)\sin(x + y) - z = 0 & (1) \\ x^2 + (y - 1)^2 + z^2 = m + 2x & (2) \\ (x + y + m\sin^2 z)\bigl[(1 - m)\ln(1 - xy) + 1\bigr] = 0 & (3) \end{cases}$$
*Tìm giá trị của tham số $m$ để hệ có nghiệm duy nhất.*

*Lời giải.*
- Nhận xét rằng PT $(2)$ của hệ có thể viết lại dưới dạng $(x - 1)^2 + (y - 1)^2 + z^2 = m + 1$. Từ đó và từ hệ trên ta thấy nếu $(x_0, y_0, z_0)$ là nghiệm của hệ thì $(y_0, x_0, z_0)$ cũng là nghiệm của hệ.
- Do đó $x = y$ là ĐK cần để hệ có nghiệm duy nhất. Với $x = y$, PT $(1)$ của hệ có dạng:
$$(2 + x^2)\sin 2x = 0 \iff x = \frac{k\pi}{2} \quad (k \in \mathbb{Z}).$$
Từ $(3)$ có $xy < 1$, suy ra $xy = \dfrac{k^2\pi^2}{4} < 1 \Rightarrow k = 0 \Rightarrow x = y = 0$.
Thay vào PT $(2)$ có $z^2 = m - 1$, PT này có nghiệm duy nhất khi $m = 1$.
- Ta chứng minh $m = 1$ thì hệ đã cho có nghiệm duy nhất. Thực vậy: với $m = 1$, PT $(3)$ có dạng $x + y + \sin^2 z = 0 \Rightarrow x + y \le 0$. PT $(2)$ có dạng $x^2 + y^2 + z^2 = 2(x + y)$. Từ đó suy ra $x = y = z = 0$, hay hệ có nghiệm duy nhất $(x, y, z) = (0, 0, 0)$.
- *Kết luận:* Hệ đã cho có nghiệm duy nhất khi và chỉ khi $m = 1$.

**Bài toán 4.** *Tìm giá trị lớn nhất của $a$ để BPT sau có ít nhất một nghiệm:*
$$\sqrt{a^3}(x - 1)^2 + \frac{\sqrt{a}}{(x - 1)^2} \le \sqrt[4]{a^3}\left|\sin\frac{\pi x}{2}\right|.$$

*Lời giải.*
- *Nhận xét.* Giả sử $x_0$ là $1$ nghiệm của BPT với ĐK $x_0 \ne 1, a \ge 0$. Khi đó
$$\sqrt{a^3}(x_0 - 1)^2 + \frac{\sqrt{a}}{(x_0 - 1)^2} \le \sqrt[4]{a^3}\left|\sin\frac{\pi x_0}{2}\right| \le \sqrt[4]{a^3}. \qquad (1)$$
Áp dụng BĐT Cô-si có:
$$\sqrt{a^3}(x_0 - 1)^2 + \frac{\sqrt{a}}{(x_0 - 1)^2} \ge 2\sqrt{\sqrt{a^3}(x_0 - 1)^2 \cdot \frac{\sqrt{a}}{(x_0 - 1)^2}} = 2a. \qquad (2)$$
- Từ $(1), (2)$ suy ra ĐK cần của tham số là $2a \le \sqrt[4]{a^3}$ hay $0 \le a \le \dfrac{1}{16}$.
- Với $a = \dfrac{1}{16}$ thì áp dụng BĐT Cô-si có
$$\frac{1}{8} \le \frac{(x - 1)^2}{64} + \frac{1}{4(x - 1)^2} \le \frac{1}{8}\left|\sin\frac{\pi x}{2}\right|$$
$$\Rightarrow \begin{cases} \left|\sin\dfrac{\pi x}{2}\right| = 1 \\ (x - 1)^4 = 2^4 \end{cases} \Rightarrow \begin{cases} \pi x = \pi + 2k\pi \ (k \in \mathbb{Z}) \\ \left[\begin{array}{l} x = -1 \\ x = 3 \end{array}\right. \end{cases} \Rightarrow \left[\begin{array}{l} x = -1 \\ x = 3. \end{array}\right.$$
- *Kết luận:* Giá trị lớn nhất của $a$ thỏa mãn đề bài là $a = \dfrac{1}{16}$.

**Bài toán 5.** *Cho hệ bất phương trình:*
$$\begin{cases} (3 - 2\sqrt{2})^y + (3 + 2\sqrt{2})^y - 3m = x^2 + 6x + 5, \\ y^2 - (m^2 - 5m + 6)x^2 = 0, \\ -6 \le x \le 0. \end{cases}$$
*Xác định giá trị của tham số $m$ để hệ có nghiệm duy nhất.*

*Lời giải.* Nhận xét rằng $(3 + 2\sqrt{2})^y = \dfrac{1}{(3 - 2\sqrt{2})^y} = (3 - 2\sqrt{2})^{-y}$.

Từ hệ trên suy ra nếu $(x_0, y_0)$ là nghiệm của hệ thì $(x_0, -y_0)$ cũng là nghiệm của hệ đó.
- Do đó ĐK cần để hệ đã cho có nghiệm duy nhất là $y_0 = -y_0 \Rightarrow y_0 = 0$. Với $y = 0$ hệ đã cho có dạng:
$$\begin{cases} 2 - 3m = x^2 + 6x + 5 & (1) \\ (m^2 - 5m + 6)x^2 = 0 & (2) \\ -6 \le x \le 0 & (3) \end{cases}$$
Từ $(2)$ nếu $x = 0$, thay vào $(1)$ thì có $m = -1$; nếu $m^2 - 5m + 6 = 0$ thì $m = 3$ hoặc $m = 2$.
- Với $m = -1$, hệ BPT có dạng
$$\begin{cases} (3 - 2\sqrt{2})^y + (3 + 2\sqrt{2})^y + 3 = x^2 + 6x + 5, \\ y^2 - 12x^2 = 0, \\ -6 \le x \le 0. \end{cases}$$
Từ $-6 \le x \le 0 \Rightarrow x^2 + 6x + 5 \le 5$, mặt khác $(3 - 2\sqrt{2})^y + (3 + 2\sqrt{2})^y + 3 = (3 - 2\sqrt{2})^y + \dfrac{1}{(3 - 2\sqrt{2})^y} + 3 \ge 5$. Do đó hệ có nghiệm duy nhất $(x, y) = (0, 0)$.
- Với $m = 3$ hoặc $m = 2$ thì PT thứ hai của hệ có dạng $y^2 = 0 \Rightarrow y = 0 \Rightarrow$ PT thứ nhất của hệ có dạng $2 - 3m = x^2 + 6x + 5$ $(4)$.
  - Với $m = 3$ thì PT $(4)$ vô nghiệm.
  - Với $m = 2$ thì PT $(4)$ có nghiệm duy nhất $x = -3$.
- *Kết luận:* Hệ BPT đã cho có nghiệm duy nhất khi và chỉ khi $m = -1$ hoặc $m = 2$.

### Bài tập đề nghị

Để kết thúc bài báo đề nghị bạn đọc giải các bài toán sau theo phương pháp trên:
1. Cho hệ PT:
$$\begin{cases} (a - 1)x^5 + y^5 = 1, \\ e^{bx} + (a - 1)by^4 = a^2. \end{cases}$$
Tìm giá trị của tham số $a$ để hệ PT có nghiệm với mọi $b$. *(ĐS: $a = -1$)*
2. Tìm $m$ để hệ:
$$\begin{cases} \dfrac{x}{y} + \sin x = m, \\ \dfrac{y}{x} + \sin y = m \end{cases}$$
có duy nhất một nghiệm thỏa mãn $0 < x \le 2\pi$, $0 < y \le 2\pi$. *(ĐS: $m = 0$ hoặc $m = 2$)*
