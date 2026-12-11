---
layout: thtt_article
title: "Dấu hiệu chia hết trong hệ thập phân"
slug: "01-dau-hieu-chia-het-trong-he-thap-phan"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Việt Hải"
issue: 299
month: "05"
year: 2002
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/299/01-dau-hieu-chia-het-trong-he-thap-phan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/299/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Trong THTT số 291 (9/2001) các bạn Nguyễn Bốn, Nguyễn Lê Hiếu đã trình bày "một tiêu chuẩn chia hết" cho các số lẻ $p$ không là bội của $5$. Phát triển ý tưởng này có thể xây dựng một tiêu chuẩn chia hết tương tự cho số lẻ $p$ không là bội $5$ để dẫn đến một dấu hiệu chia hết cho $p$ một cách tổng quát trong hệ thập phân.

Trong bài này ta luôn kí hiệu $p$ là số lẻ lớn hơn $1$ mà không là bội của $5$, nghĩa là $(p, 10) = 1$. Với $p \in \mathbb{N}^*$ và các số $m, n, t \in \mathbb{Z}$ thỏa mãn $m = pt + n$ ta cũng viết là $m \equiv n \pmod p$.

**Mệnh đề 1.** *Với mỗi số $p = 10s + r$ với $r = 1, 3, 7, 9$ luôn tìm được số nguyên $k$ (phụ thuộc vào $s, r$) để $10k \equiv 1 \pmod p$, nghĩa là $10k - 1$ chia hết cho $p$.*

**Chứng minh:**
- Với $p = 10s + 1$ ta chọn $k \equiv -s \pmod p$ hay $k = pt - s$ ($t \in \mathbb{Z}$) thì $10k - 1 = 10(pt - s) - 1 = 10pt - (10s + 1) = p(10t - 1)$.
- Với $p = 10s + 3$ ta chọn $k \equiv 3s + 1 \pmod p$ hay $k = pt + 3s + 1$ ($t \in \mathbb{Z}$) thì $10k - 1 = 10(pt + 3s + 1) - 1 = 10pt + 3(10s + 3) = p(10t + 3)$.
- Với $p = 10s + 7$ ta chọn $k \equiv -(3s + 2) \pmod p$ hay $k = pt - 3s - 2$ ($t \in \mathbb{Z}$) thì $10k - 1 = 10(pt - 3s - 2) - 1 = 10pt - 3(10s + 7) = p(10t - 3)$.
- Với $p = 10s + 9$ ta chọn $k \equiv s + 1 \pmod p$ hay $k = pt + s + 1$ ($t \in \mathbb{Z}$) thì $10k - 1 = 10(pt + s + 1) - 1 = 10pt + (10s + 9) = p(10t + 1)$ (đpcm).

Từ cách chọn trên dễ thấy rằng:
- Với $p = 10s \pm 1$ thì $|k| \le \dfrac{p + 1}{10}$.
- Với $p = 10s \pm 3$ thì $|k| \le \dfrac{p}{3}$.

Trong bảng dưới đây đã chọn số $k$ có giá trị tuyệt đối nhỏ nhất tương ứng với số lẻ $p$ không là bội $5$ mà $p \le 101$, trong đó $p$ là số nguyên tố thì được in đậm.

| $p$ | **3** | **7** | 9 | **11** | **13** | **17** | **19** | 21 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $k$ | 1 | $-2$ | 1 | $-1$ | 4 | $-5$ | 2 | $-2$ |

| $p$ | **23** | 27 | **29** | **31** | 33 | **37** | 39 | **41** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $k$ | 7 | $-8$ | 3 | $-3$ | 10 | $-11$ | 4 | $-4$ |

| $p$ | **43** | **47** | 49 | 51 | **53** | 57 | **59** | **61** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $k$ | 13 | $-14$ | 5 | $-5$ | 16 | $-17$ | 6 | $-6$ |

| $p$ | 63 | **67** | 69 | **71** | **73** | 77 | **79** | 81 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $k$ | 19 | $-20$ | 7 | $-7$ | 22 | $-23$ | 8 | $-8$ |

| $p$ | **83** | 87 | **89** | 91 | 93 | **97** | 99 | **101** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $k$ | 25 | $-26$ | 9 | $-9$ | 28 | $-29$ | 10 | $-10$ |

**Mệnh đề 2.** *Số tự nhiên $N = \overline{a_1a_2a_3\ldots a_t}$ có cùng số dư với số nguyên $10^{t-1} \cdot D = 10^{t-1}(a_1 + ka_2 + k^2a_3 + \ldots + k^{t-1}a_t)$ khi chia cho số $p = 10s + r$ với $r = 1, 3, 7, 9$, còn $k$ là số thỏa mãn $10k \equiv 1 \pmod p$.*

*Nói ngắn gọn là $N \equiv 10^{t-1}D \pmod p$.*

**Chứng minh:** Ta chứng minh bằng quy nạp theo $t$.
- Với $t = 1$ thì $N = 1 \times D = a_1$, mệnh đề (MĐ) đúng.
- Giả sử MĐ đúng với $t$. Xét số $N_1$ có $t + 1$ chữ số: $N_1 = \overline{a_1a_2\ldots a_ta_{t+1}} = 10N + a_{t+1}$ với $N = \overline{a_1a_2\ldots a_t}$.

Theo MĐ1 có $10k - 1 = pv$ với $v \in \mathbb{Z}$. Từ đó:
$$N_1 = 10N + a_{t+1} = 10(N + ka_{t+1}) - (10k - 1)a_{t+1} = 10(N + ka_{t+1}) - pva_{t+1}$$
hay $N_1 \equiv 10N + 10ka_{t+1} \pmod p$.

Theo giả thiết quy nạp thì $N \equiv 10^{t-1}D \pmod p$ nên:
$$N_1 \equiv 10^t D + 10ka_{t+1} \pmod p \qquad (1)$$

Xét:
$$\begin{aligned}
10^t D_1 &= 10^t\left(a_1 + ka_2 + \ldots + k^{t-1}a_t + k^t a_{t+1}\right) \\
&= 10^t \cdot D + 10^t k^t a_{t+1} \\
&= 10^t \cdot D + 10k\left(10^{t-1}k^{t-1} - 1\right)a_{t+1} + 10ka_{t+1}.
\end{aligned}$$

Với $t > 1$ thì $10^{t-1}k^{t-1} - 1$ chia hết cho $10k - 1 = pv$ nên:
$$10^t D_1 \equiv 10^t \cdot D + 10ka_{t+1} \pmod p \qquad (2)$$
Với $t = 1$ thì $10^t D_1 = 10^t \cdot D + 10ka_{t+1}$ cũng có $(2)$.

So sánh $(1)$ và $(2)$ rút ra $N_1 \equiv 10^t D_1 \pmod p$, nghĩa là MĐ đúng với $t + 1$. Vậy MĐ2 đúng với mọi $t \in \mathbb{N}^*$.

Từ MĐ2 rút ra ngay hệ quả sau.

**Mệnh đề 3.** *Số tự nhiên $N = \overline{a_1a_2\ldots a_t}$ chia hết cho $p$ khi và chỉ khi $D = a_1 + ka_2 + k^2a_3 + \ldots + k^{t-1}a_t$ chia hết cho $p$, trong đó $p = 10s + r$ với $r = 1, 3, 7, 9$, còn $k$ là số thỏa mãn $10k \equiv 1 \pmod p$.*

Như vậy dấu hiệu chia hết cho số $p = 10s + r$ ($r = 1, 3, 7, 9$) tương ứng với một dãy số, gọi là *dãy số chia cho $p$*, kí hiệu là $d_p = (1, k, k^2, k^3, \ldots)$.

Dưới đây áp dụng MĐ3 cho các số $p = 3, 7, 9, 11, 13, 17, 19$ và sử dụng bảng giá trị $k$ ứng với $p$ ở trên ta tìm được *dãy số chia cho $p$*, trong đó các số của dãy được tính sao cho giá trị tuyệt đối của số đó nhỏ hơn $\dfrac{p + 1}{2}$. Các dãy số này tuần hoàn, gọi chu kì tuần hoàn là $h$:
- $d_3 = d_9 = (1, 1, 1, 1, \ldots)$, $h = 1$
- $d_7 = (1, -2, 4, -1, 2, -4, 1, -2, \ldots)$, $h = 6$
- $d_{11} = (1, -1, 1, -1, 1, \ldots)$, $h = 2$
- $d_{13} = (1, 4, 3, -1, -4, -3, 1, \ldots)$, $h = 6$
- $d_{17} = (1, -5, 8, -6, -4, 3, 2, 7, -1, 5, \ldots)$, $h = 16$
- $d_{19} = (1, 2, 4, 8, -3, -6, 7, -5, 9, -1, \ldots)$, $h = 18$.

**Mệnh đề 4.** *Dãy số chia cho số lẻ $p$ không là bội $5$ là dãy số tuần hoàn có chu kì là ước số của số Ơle $\varphi(p)$.*

**Chứng minh:** Số $k$ được chọn thỏa mãn $10k \equiv 1 \pmod p$ nên $(k, p) = 1$. Theo định lí Ơle thì $k^{\varphi(p)} \equiv 1 \pmod p$, trong đó $p = p_1^{\alpha_1}\ldots p_s^{\alpha_s}$ là sự phân tích $p$ ra thừa số nguyên tố,
$$\varphi(p) = \prod_{i=1}^s \varphi\!\left(p_i^{\alpha_i}\right) = \prod_{i=1}^s p_i^{\alpha_i - 1}(p_i - 1).$$

Gọi $h$ là ước số nhỏ nhất của $\varphi(p)$ thỏa mãn $k^h \equiv 1 \pmod p$. Với mỗi số $t = hq + r$ ($0 \le r \le h - 1$) ta có $k^t = k^{hq + r} = k^{hq} \cdot k^r \equiv k^r \pmod p$, với mọi $r = 0, 1, \ldots, h - 1$, suy ra dãy số $1, k, k^2, \ldots, k^{h-1}, 1, \ldots$ là dãy số tuần hoàn có chu kì $h$.

Từ bảng tính $k$ trên, các bạn có thể tính được dãy số chia cho mỗi số $p \le 101$ mà $(p, 10) = 1$.

### Tìm số dư trong phép chia cho $p$

Khi đã tính sẵn được dãy số $d_p$, ta có thể tìm được khá đơn giản và nhanh (đặc biệt với $p$ khá lớn) số dư $R$ trong phép chia số $N = \overline{a_1a_2\ldots a_t}$ cho $p$ nhờ MĐ 2, đó là $R \equiv 10^{t-1} \cdot D \pmod p$ với $0 \le R < p$.

**Ví dụ 1.** *Tìm giá trị của $a$ sao cho số $N = \overline{35a65148}$ chia hết cho $13$.*

**Giải.** $D = 3 + 4 \cdot 5 + 3 \cdot a - 1 \cdot 6 - 4 \cdot 5 - 3 \cdot 1 + 1 \cdot 4 + 4 \cdot 8 = 30 + 3a = 3(10 + a) \pmod{13}$ nên $N \vdots 13 \iff D \vdots 13 \iff a = 3$.

**Ví dụ 2.** *Tìm số dư của số $N = 35265148$ khi chia cho $13$.*

**Giải.** Tính như trên được $D = 36 \equiv -3 \pmod{13}$.

Từ $t = 8$ có $10^7 \equiv (-3)^7 \equiv 9^3(-3) \equiv (-4)^3(-3) \equiv 16 \cdot 12 \equiv -3 \equiv 10 \pmod{13}$.

Suy ra $R \equiv 10(-3) = -30 \equiv 9 \pmod{13}$ nên số dư $R = 9$.

**Ví dụ 3.** *Gọi $N$ là số viết bởi $m$ chữ số $a$ như nhau. Chứng minh rằng:*
a) $N \vdots 13 \iff m \vdots 6$;
b) $N \vdots 17 \iff m \vdots 16$;
c) $N \vdots 19 \iff m \vdots 18$.

**Giải.** Vì $(a, p) = 1$ với $p = 13, 17, 19$ nên $N = a \times M \vdots p \iff M \vdots p$, trong đó $M$ viết bởi toàn chữ số $1$. Gọi $d_p = (r_1, r_2, \ldots, r_h)$ là chu kì nhỏ nhất của dãy số chia cho $p$. Ta thấy $\displaystyle\sum_{i=1}^h r_i \equiv 0 \pmod p$ còn $\displaystyle\sum_{i=1}^s r_i \not\equiv 0 \pmod p$ với mọi $s = 1, 2, \ldots, h - 1$, từ MĐ3 suy ra điều phải chứng minh.

Từ các kết quả trên các bạn có thể phát triển thêm nhiều vấn đề thú vị hơn nữa.
