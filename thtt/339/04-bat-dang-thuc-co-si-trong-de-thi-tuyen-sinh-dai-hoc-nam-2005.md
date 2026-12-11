---
layout: thtt_article
title: "Bất đẳng thức Cô-si trong đề thi tuyển sinh Đại học năm 2005"
slug: "04-bat-dang-thuc-co-si-trong-de-thi-tuyen-sinh-dai-hoc-nam-2005"
section: "Chuẩn bị thi vào Đại học"
author: "Đặng Thanh Hải"
issue: 339
month: "09"
year: 2005
magazine_pages: "4–5"
pages: "4–5"
lang: vi
permalink: /thtt/339/04-bat-dang-thuc-co-si-trong-de-thi-tuyen-sinh-dai-hoc-nam-2005/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/339/photos/banner-chuan-bi-thi-dai-hoc.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị thi vào Đại học">
</figure>

*ĐẶNG THANH HẢI (Hà Tây)*

Bất đẳng thức (BĐT) Cô-si có nhiều ứng dụng để giải quyết các dạng bài toán khác nhau như: Chứng minh BĐT; Tìm giá trị lớn nhất và nhỏ nhất của hàm số; Giải và biện luận phương trình, bất phương trình; ...

Sau đây xin nhắc lại BĐT Cô-si và ứng dụng nó để giải một số bài toán trong đề thi tuyển sinh vào Đại học, Cao đẳng năm 2005.

### Bất đẳng thức Cô-si

Cho $n$ số thực không âm $a_1, a_2, \dots, a_n$ thì ta luôn có

$$\frac{a_1 + a_2 + \dots + a_n}{n} \ge \sqrt[n]{a_1 a_2 \cdots a_n}. \qquad (*)$$

Đẳng thức xảy ra khi và chỉ khi $a_1 = a_2 = \dots = a_n$.

### Bài toán 1 (Câu V, khối A)

*Cho $x, y, z$ là các số dương thỏa mãn $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 4$. Chứng minh rằng*

$$\frac{1}{2x + y + z} + \frac{1}{x + 2y + z} + \frac{1}{x + y + 2z} \le 1.$$

**Lời giải.** *(Xem THTT số 337, tháng 7 năm 2005)*

Với kĩ thuật "tách số" có thể tổng quát hóa bài toán này theo hướng sau:

### Bài toán 2

*Cho $n$ số thực dương $a_1, a_2, \dots, a_n$, thỏa mãn $\dfrac{1}{a_1} + \dfrac{1}{a_2} + \dots + \dfrac{1}{a_n} = k$ ($k > 0$ cho trước). Chứng minh rằng*

$$\frac{1}{m_1 a_1 + m_2 a_2 + \dots + m_n a_n} + \frac{1}{m_2 a_1 + \dots + m_n a_{n-1} + m_1 a_n} + \dots + \frac{1}{m_n a_1 + m_1 a_2 + \dots + m_{n-1} a_n} \le \frac{k}{m_1 + m_2 + \dots + m_n}$$

*trong đó $m_1, m_2, \dots, m_n$ là các số nguyên dương tùy ý.*

(Bài toán 1 là trường hợp riêng của bài toán 2 khi $k = 4, n = 3, m_1 = 2, m_2 = m_3 = 1$).

**Hướng dẫn.** Áp dụng BĐT $(*)$ cho $m = m_1 + m_2 + \dots + m_n$ số, trong đó $m_1$ số $a_1$, $m_2$ số $a_2$, ..., $m_n$ số $a_n$ được

$$(a_1 + \dots + a_1) + (a_2 + \dots + a_2) + \dots + (a_n + \dots + a_n) \ge m\sqrt[m]{a_1^{m_1} a_2^{m_2} \cdots a_n^{m_n}}. \qquad (3)$$

Lại áp dụng BĐT Cô-si cho $m$ số, trong đó $m_1$ số $\dfrac{1}{a_1}$, ..., $m_n$ số $\dfrac{1}{a_n}$ được

$$\left(\frac{1}{a_1} + \dots + \frac{1}{a_1}\right) + \left(\frac{1}{a_2} + \dots + \frac{1}{a_2}\right) + \dots + \left(\frac{1}{a_n} + \dots + \frac{1}{a_n}\right) \ge \frac{m}{\sqrt[m]{a_1^{m_1} a_2^{m_2} \cdots a_n^{m_n}}}. \qquad (4)$$

Từ $(3)$, $(4)$ có:

$$\left(\frac{m_1}{a_1} + \frac{m_2}{a_2} + \dots + \frac{m_n}{a_n}\right)(m_1 a_1 + m_2 a_2 + \dots + m_n a_n) \ge m^2$$

$$\Rightarrow \frac{1}{m_1 a_1 + m_2 a_2 + \dots + m_n a_n} \le \frac{1}{m^2}\left(\frac{m_1}{a_1} + \frac{m_2}{a_2} + \dots + \frac{m_n}{a_n}\right).$$

Đánh giá tương tự cho các phân thức còn lại, dẫn đến điều phải chứng minh. Đẳng thức xảy ra khi và chỉ khi $a_1 = a_2 = \dots = a_n = \dfrac{n}{k}$.

### Bài toán 3 (Câu V, khối B)

*Chứng minh rằng với mọi $x \in \mathbb{R}$, ta có:*

$$\left(\frac{12}{5}\right)^x + \left(\frac{15}{4}\right)^x + \left(\frac{20}{3}\right)^x \ge 3^x + 4^x + 5^x.$$

*Khi nào đẳng thức xảy ra?*

**Lời giải.** Áp dụng BĐT Cô-si cho hai số:

$$\begin{cases}
\left(\dfrac{12}{5}\right)^x + \left(\dfrac{15}{4}\right)^x \ge 2\sqrt{\left(\dfrac{12 \cdot 15}{5 \cdot 4}\right)^x} = 2 \cdot 3^x \\
\left(\dfrac{15}{4}\right)^x + \left(\dfrac{20}{3}\right)^x \ge 2\sqrt{\left(\dfrac{15 \cdot 20}{4 \cdot 3}\right)^x} = 2 \cdot 5^x \\
\left(\dfrac{20}{3}\right)^x + \left(\dfrac{12}{5}\right)^x \ge 2\sqrt{\left(\dfrac{20 \cdot 12}{3 \cdot 5}\right)^x} = 2 \cdot 4^x.
\end{cases}$$

Cộng theo từng vế của ba BĐT cùng chiều trên với nhau ta được

$$\left(\frac{12}{5}\right)^x + \left(\frac{15}{4}\right)^x + \left(\frac{20}{3}\right)^x \ge 3^x + 4^x + 5^x, \quad (\forall x \in \mathbb{R}).$$

Đẳng thức xảy ra khi và chỉ khi

$$\left(\frac{12}{5}\right)^x = \left(\frac{15}{4}\right)^x = \left(\frac{20}{3}\right)^x \Leftrightarrow x = 0.$$

Đặt $a = 3, b = 4, c = 5$, ta đi đến bài toán tổng quát sau.

### Bài toán 4

*Cho $a, b, c$ là các số dương tùy ý. Chứng minh rằng với mọi $x \in \mathbb{R}$, ta có:*

$$\left(\frac{ab}{c}\right)^x + \left(\frac{bc}{a}\right)^x + \left(\frac{ca}{b}\right)^x \ge a^x + b^x + c^x.$$

**Hướng dẫn.** Chứng minh tương tự Bài toán 3.

### Bài toán 5 (Câu V, khối D)

*Cho các số dương $x, y, z$ thỏa mãn $xyz = 1$. Chứng minh rằng:*

$$\frac{\sqrt{1 + x^3 + y^3}}{xy} + \frac{\sqrt{1 + y^3 + z^3}}{yz} + \frac{\sqrt{1 + z^3 + x^3}}{zx} \ge 3\sqrt{3}.$$

*Khi nào đẳng thức xảy ra?*

**Lời giải.** Đặt

$$S = \frac{\sqrt{1 + x^3 + y^3}}{xy} + \frac{\sqrt{1 + y^3 + z^3}}{yz} + \frac{\sqrt{1 + z^3 + x^3}}{zx}.$$

Áp dụng BĐT Cô-si cho ba số dương, ta có

$$\begin{cases}
1 + x^3 + y^3 \ge 3\sqrt[3]{x^3 y^3} = 3xy \\
1 + y^3 + z^3 \ge 3yz \\
1 + z^3 + x^3 \ge 3zx.
\end{cases}$$

Từ đó ta có:

$$S \ge \sqrt{3}\left(\frac{\sqrt{xy}}{xy} + \frac{\sqrt{yz}}{yz} + \frac{\sqrt{zx}}{zx}\right) \Rightarrow S \ge \sqrt{3}\left(\frac{1}{\sqrt{xy}} + \frac{1}{\sqrt{yz}} + \frac{1}{\sqrt{zx}}\right).$$

Lại áp dụng BĐT Cô-si cho ba số dương $\dfrac{1}{\sqrt{xy}}, \dfrac{1}{\sqrt{yz}}, \dfrac{1}{\sqrt{zx}}$ ta được

$$S \ge 3\sqrt{3}\frac{1}{\sqrt[6]{x^2 y^2 z^2}} = 3\sqrt{3} \quad \text{(đpcm)}.$$

Đẳng thức xảy ra $\Leftrightarrow x = y = z = 1$.

Một cách tự nhiên, ta đi đến bài toán tổng quát sau:

### Bài toán 6

*Cho các số dương $a_1, a_2, \dots, a_n$ thỏa mãn $a_1 a_2 \cdots a_n = 1$. Chứng minh rằng:*

$$\frac{\sqrt[m]{1 + a_1^p + \dots + a_{n-1}^p}}{(a_1 a_2 \cdots a_{n-1})^q} + \frac{\sqrt[m]{1 + a_2^p + \dots + a_n^p}}{(a_2 a_3 \cdots a_n)^q} + \dots + \frac{\sqrt[m]{1 + a_n^p + a_1^p + \dots + a_{n-2}^p}}{(a_n a_1 \cdots a_{n-2})^q} \ge n\sqrt[m]{n}$$

*trong đó $m \ge 2$ là số nguyên dương, $p, q$ là các số thực tùy ý.*

**Hướng dẫn.** Áp dụng BĐT $(*)$ cho $n$ số:

$$1 + a_1^p + \dots + a_{n-1}^p \ge n\sqrt[n]{(a_1 a_2 \cdots a_{n-1})^p}.$$
