---
layout: thtt_article
title: "Một mở rộng của bất đẳng thức hoán vị"
issue: 508
section: "Phương pháp giải toán"
author: "Nguyễn Đình Dũng (Khoa Toán – Cơ – Tin học, Trường ĐHKHTN, ĐHQG Hà Nội)"
pages: "37-41"
permalink: /thtt/508/mot-mo-rong-cua-bat-dang-thuc-hoan-vi/
---

<figure class="thtt-fig thtt-header">
  <img src="{{ '/public/thtt/508/photos/header-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán" />
</figure>

Bất đẳng thức hoán vị (*rearrangement inequality*) đối với hai dãy số đơn điệu là công cụ quen thuộc trong giải toán sơ cấp. Khi mở rộng lên $k$ dãy đơn điệu với $k > 2$, bất đẳng thức không còn đúng nói chung, nhưng nếu bổ sung điều kiện cùng dấu (đều dương hoặc đều âm) thì kết quả tương tự vẫn giữ nguyên. Bài viết giới thiệu mở rộng này cùng các ứng dụng.

## 1. Nhắc lại về bất đẳng thức hoán vị

Cho hai dãy số thực hữu hạn $a_1, a_2, \dots, a_n$ và $b_1, b_2, \dots, b_n$ thỏa mãn điều kiện:
$$\begin{cases} a_1 \le a_2 \le \dots \le a_n, \\ b_1 \le b_2 \le \dots \le b_n. \end{cases} \tag{*}$$
Giả sử $(b'_1, b'_2, \dots, b'_n)$ là một hoán vị tùy ý của $(b_1, b_2, \dots, b_n)$. Khi đó:
$$a_1 b_n + a_2 b_{n-1} + \dots + a_n b_1 \le a_1 b'_1 + a_2 b'_2 + \dots + a_n b'_n \le a_1 b_1 + a_2 b_2 + \dots + a_n b_n. \tag{1.1}$$

**Chứng minh.** Trước hết xét bất đẳng thức:
$$a_1 b'_1 + a_2 b'_2 + \dots + a_n b'_n \le a_1 b_1 + a_2 b_2 + \dots + a_n b_n. \tag{1.2}$$
Đặt $S = a_1 b'_1 + \dots + a_i b'_i + \dots + a_n b'_n$ và $S^* = a_1 b_1 + \dots + a_n b_n$. Nếu $b_1 = b'_i$, ta đổi chỗ $b'_1$ và $b'_i$ để lập tổng mới $S' = a_1 b_1 + a_2 b'_2 + \dots + a_i b'_1 + \dots + a_n b'_n$. Khi đó:
$$S' - S = (a_i - a_1)(b'_1 - b_1) \ge 0 \implies S' \ge S.$$
Lặp lại tối đa $n - 1$ bước đổi chỗ ta thu được $(1.2)$. Vế còn lại của $(1.1)$ được chứng minh tương tự.

*Nhận xét.*
a) Với $k \ge 3$ dãy số thực bất kỳ thỏa mãn $(*)$, bất đẳng thức tương tự $(1.1)$ không còn đúng. Chẳng hạn xét ba dãy:
$$\begin{cases} -3 < -2 < -1, \\ -3 < -2 < -1, \\ 1 < 2 < 3. \end{cases}$$
Ta có $S^* = (-3)(-3)\cdot 1 + (-2)(-2)\cdot 2 + (-1)(-1)\cdot 3 = 20$, trong khi $S = (-3)(-3)\cdot 3 + (-2)(-2)\cdot 2 + (-1)(-1)\cdot 1 = 36 > S^*$.
b) Nếu mọi phần tử của cả $k$ dãy ($k \ge 3$) đều dương hoặc đều âm, ta vẫn có kết quả mở rộng sau đây.

## 2. Bất đẳng thức hoán vị mở rộng

Cho $k$ dãy số dương $a_1^{(j)}, a_2^{(j)}, \dots, a_n^{(j)}$ ($j = 1, 2, \dots, k$) thỏa mãn:
$$\begin{cases} 0 < a_1^{(1)} \le a_2^{(1)} \le \dots \le a_n^{(1)}, \\ 0 < a_1^{(2)} \le a_2^{(2)} \le \dots \le a_n^{(2)}, \\ \dots\dots\dots\dots\dots\dots\dots\dots\dots \\ 0 < a_1^{(k)} \le a_2^{(k)} \le \dots \le a_n^{(k)}. \end{cases}$$
Gọi $(b_1^{(j)}, b_2^{(j)}, \dots, b_n^{(j)})$ là một hoán vị tùy ý của $(a_1^{(j)}, \dots, a_n^{(j)})$ với $j = 2, 3, \dots, k$. Khi đó:
$$\sum_{i=1}^n a_i^{(1)} b_i^{(2)} \cdots b_i^{(k)} \le \sum_{i=1}^n a_i^{(1)} a_i^{(2)} \cdots a_i^{(k)}. \tag{2.1}$$

Để chứng minh $(2.1)$, ta dùng bổ đề sau:

**Bổ đề.** Cho $0 < a < d$ và hai số $b, c \in [a; d]$ thỏa mãn $bc = ad$. Khi đó:
$$a + d \ge b + c. \tag{2.2}$$

*Chứng minh bổ đề.* Đặt $P = bc = ad$, suy ra $c = \frac{P}{b}$, $d = \frac{P}{a}$. Bất đẳng thức $(2.2)$ tương đương với:
$$a - b + \frac{P}{a} - \frac{P}{b} \ge 0 \iff (b - a)\left(\frac{P}{ab} - 1\right) \ge 0. \tag{2.3}$$
Vì $b \ge a$ và $\frac{P}{ab} \ge \frac{P}{ad} = 1$, nên $(2.3)$ hiển nhiên đúng.

**Chứng minh (2.1).** Đặt $S = \sum_{i=1}^n a_i^{(1)} b_i^{(2)} \cdots b_i^{(k)}$ và $S^* = \sum_{i=1}^n a_i^{(1)} a_i^{(2)} \cdots a_i^{(k)}$. Giả sử $a_1^{(2)} = b_i^{(2)}$.
- **Trường hợp a:** $b_1^{(3)} \cdots b_1^{(k)} \le b_i^{(3)} \cdots b_i^{(k)}$. Lập tổng $S'$ bằng cách đổi chỗ $b_1^{(2)}$ và $b_i^{(2)}$ trong $S$. Đặt:
  $$a = a_1^{(1)} a_1^{(2)} b_1^{(3)} \cdots b_1^{(k)}, \quad d = a_i^{(1)} b_1^{(2)} b_i^{(3)} \cdots b_i^{(k)},$$
  $$b = a_1^{(1)} b_1^{(2)} b_1^{(3)} \cdots b_1^{(k)}, \quad c = a_i^{(1)} a_1^{(2)} b_i^{(3)} \cdots b_i^{(k)}.$$
  Dễ thấy $0 < a \le d$, $b, c \in [a; d]$ và $ad = bc$, nên theo bổ đề: $S' - S = (a + d) - (b + c) \ge 0 \implies S' \ge S$.
- **Trường hợp b:** $b_1^{(3)} \cdots b_1^{(k)} \ge b_i^{(3)} \cdots b_i^{(k)}$. Lập tổng $S''$ bằng cách đồng thời đổi chỗ $b_1^{(2)}$ với $b_i^{(2)}$ và tích $b_1^{(3)} \cdots b_1^{(k)}$ với $b_i^{(3)} \cdots b_i^{(k)}$. Đặt:
  $$a' = a_1^{(1)} a_1^{(2)} b_i^{(3)} \cdots b_i^{(k)}, \quad d' = a_i^{(1)} b_1^{(2)} b_1^{(3)} \cdots b_1^{(k)},$$
  $$b = a_1^{(1)} b_1^{(2)} b_1^{(3)} \cdots b_1^{(k)}, \quad c = a_i^{(1)} a_1^{(2)} b_i^{(3)} \cdots b_i^{(k)}.$$
  Ta cũng có $0 < a' \le d'$, $b, c \in [a'; d']$ và $a'd' = bc$, nên theo bổ đề $S'' - S = (a' + d') - (b + c) \ge 0 \implies S'' \ge S$.

Bằng cách sắp xếp lần lượt từng vị trí sau hữu hạn bước, ta thu được $S \le S^*$.

**Hệ quả.** Nếu $k$ dãy số âm thỏa mãn:
$$\begin{cases} a_1^{(1)} \le a_2^{(1)} \le \dots \le a_n^{(1)} < 0, \\ a_1^{(2)} \le a_2^{(2)} \le \dots \le a_n^{(2)} < 0, \\ \dots\dots\dots\dots\dots\dots\dots\dots\dots \\ a_1^{(k)} \le a_2^{(k)} \le \dots \le a_n^{(k)} < 0, \end{cases} \tag{2.4}$$
thì $\sum_{i=1}^n a_i^{(1)} b_i^{(2)} \cdots b_i^{(k)} \le \sum_{i=1}^n a_i^{(1)} a_i^{(2)} \cdots a_i^{(k)}$ nếu $k$ chẵn, và đổi chiều $\ge$ nếu $k$ lẻ.

*Chứng minh.* Xét các dãy số dương $-a_1^{(j)} \ge -a_2^{(j)} \ge \dots \ge -a_n^{(j)} > 0$. Áp dụng $(2.1)$ ta có:
$$(-1)^k \sum_{i=1}^n a_i^{(1)} b_i^{(2)} \cdots b_i^{(k)} \le (-1)^k \sum_{i=1}^n a_i^{(1)} a_i^{(2)} \cdots a_i^{(k)}. \tag{2.5}$$
Chia hai vế cho $(-1)^k$ với $k = 2l$ hoặc $k = 2l + 1$ ta được ngay điều phải chứng minh.

## 3. Một số áp dụng của bất đẳng thức hoán vị mở rộng

### Bài toán 1
Cho $A, B, C$ là ba góc của tam giác ứng với ba cạnh $a, b, c$. Chứng minh:
$$aB\sin C + bC\sin A + cA\sin B \le aA\sin A + bB\sin B + cC\sin C.$$

**Lời giải.** Không mất tính tổng quát giả sử $a \le b \le c$. Khi đó $A \le B \le C$ và $\sin A \le \sin B \le \sin C$. Áp dụng bất đẳng thức hoán vị mở rộng cho ba dãy dương này ta có đpcm.

### Bài toán 2
Cho $A, B, C$ là ba góc của tam giác. Chứng minh:
$$\frac{1}{2}\left(\frac{A\sin B}{\cos\frac{C}{2}} + \frac{B\sin C}{\cos\frac{A}{2}} + \frac{C\sin A}{\cos\frac{B}{2}}\right) \le A\sin\frac{A}{2} + B\sin\frac{B}{2} + C\sin\frac{C}{2}.$$

**Lời giải.** Giả sử $A \le B \le C$ (1). Theo định lý sin, $\sin A \le \sin B \le \sin C$ (2). Do $y = \cos x$ nghịch biến trên $(0; \pi)$ nên $\cos\frac{A}{2} \ge \cos\frac{B}{2} \ge \cos\frac{C}{2}$, suy ra:
$$\frac{1}{\cos\frac{A}{2}} \le \frac{1}{\cos\frac{B}{2}} \le \frac{1}{\cos\frac{C}{2}}. \tag{3}$$
Áp dụng bất đẳng thức hoán vị mở rộng cho ba dãy dương (1), (2), (3):
$$\frac{A\sin B}{\cos\frac{C}{2}} + \frac{B\sin C}{\cos\frac{A}{2}} + \frac{C\sin A}{\cos\frac{B}{2}} \le \frac{A\sin A}{\cos\frac{A}{2}} + \frac{B\sin B}{\cos\frac{B}{2}} + \frac{C\sin C}{\cos\frac{C}{2}} = 2\left(A\sin\frac{A}{2} + B\sin\frac{B}{2} + C\sin\frac{C}{2}\right).$$
Chia hai vế cho 2 ta được đpcm.

### Bài toán 3
Gọi $m_a, m_b, m_c$ là ba đường trung tuyến ứng với các góc $A, B, C$ của $\triangle ABC$. Chứng minh:
$$\frac{m_a\cos\frac{B}{2}}{\sin C} + \frac{m_b\cos\frac{C}{2}}{\sin A} + \frac{m_c\cos\frac{A}{2}}{\sin B} \le \frac{1}{2}\left(\frac{m_a}{\sin\frac{A}{2}} + \frac{m_b}{\sin\frac{B}{2}} + \frac{m_c}{\sin\frac{C}{2}}\right).$$

**Lời giải.** Giả sử $a \ge b \ge c$. Khi đó ta có ba dãy dương cùng tăng:
$$0 < m_a \le m_b \le m_c, \quad 0 < \cos\frac{A}{2} \le \cos\frac{B}{2} \le \cos\frac{C}{2}, \quad 0 < \frac{1}{\sin A} \le \frac{1}{\sin B} \le \frac{1}{\sin C}.$$
Áp dụng bất đẳng thức hoán vị mở rộng:
$$\frac{m_a\cos\frac{B}{2}}{\sin C} + \frac{m_b\cos\frac{C}{2}}{\sin A} + \frac{m_c\cos\frac{A}{2}}{\sin B} \le \frac{m_a\cos\frac{A}{2}}{\sin A} + \frac{m_b\cos\frac{B}{2}}{\sin B} + \frac{m_c\cos\frac{C}{2}}{\sin C} = \frac{1}{2}\left(\frac{m_a}{\sin\frac{A}{2}} + \frac{m_b}{\sin\frac{B}{2}} + \frac{m_c}{\sin\frac{C}{2}}\right).$$

### Bài toán 4
Gọi $l_a, l_b, l_c$ là ba đường phân giác ứng với các cạnh $a, b, c$ của $\triangle ABC$. Chứng minh:
$$\frac{1}{2}\left(\frac{\sin A}{l_b\cos\frac{C}{2}} + \frac{\sin B}{l_c\cos\frac{A}{2}} + \frac{\sin C}{l_a\cos\frac{B}{2}}\right) \le \frac{\sin\frac{A}{2}}{l_a} + \frac{\sin\frac{B}{2}}{l_b} + \frac{\sin\frac{C}{2}}{l_c}.$$

**Lời giải.** Giả sử $a \le b \le c$. Khi đó $l_a \ge l_b \ge l_c$, nên:
$$\frac{1}{l_a} \le \frac{1}{l_b} \le \frac{1}{l_c}, \quad \sin A \le \sin B \le \sin C, \quad \frac{1}{\cos\frac{A}{2}} \le \frac{1}{\cos\frac{B}{2}} \le \frac{1}{\cos\frac{C}{2}}.$$
Áp dụng bất đẳng thức hoán vị mở rộng:
$$\frac{\sin A}{l_b\cos\frac{C}{2}} + \frac{\sin B}{l_c\cos\frac{A}{2}} + \frac{\sin C}{l_a\cos\frac{B}{2}} \le \frac{\sin A}{l_a\cos\frac{A}{2}} + \frac{\sin B}{l_b\cos\frac{B}{2}} + \frac{\sin C}{l_c\cos\frac{C}{2}} = 2\left(\frac{\sin\frac{A}{2}}{l_a} + \frac{\sin\frac{B}{2}}{l_b} + \frac{\sin\frac{C}{2}}{l_c}\right).$$

### Bài toán 5
Cho $A, B, C$ là ba góc của tam giác. Chứng minh:
$$\frac{A\sin\frac{B}{2}}{\cos\frac{C}{2}} + \frac{B\sin\frac{C}{2}}{\cos\frac{A}{2}} + \frac{C\sin\frac{A}{2}}{\cos\frac{B}{2}} \le A\tan\frac{A}{2} + B\tan\frac{B}{2} + C\tan\frac{C}{2}.$$

**Lời giải.** Giả sử $A \le B \le C$. Vì $y = \sin x$ đồng biến và $y = \cos x$ nghịch biến trên $\left(0; \frac{\pi}{2}\right)$ nên:
$$\sin\frac{A}{2} \le \sin\frac{B}{2} \le \sin\frac{C}{2}, \qquad \frac{1}{\cos\frac{A}{2}} \le \frac{1}{\cos\frac{B}{2}} \le \frac{1}{\cos\frac{C}{2}}.$$
Áp dụng bất đẳng thức hoán vị mở rộng cho ba dãy dương này ta có ngay kết luận.

### Bài toán 6
Cho $0 < a_1 \le a_2 \le \dots \le a_n$ và $b_1 \le b_2 \le \dots \le b_n$. Giả sử $(b'_1, \dots, b'_n)$ là một hoán vị tùy ý của $(b_1, \dots, b_n)$. Chứng minh:
$$a_1^{b'_1} a_2^{b'_2} \cdots a_n^{b'_n} \le a_1^{b_1} a_2^{b_2} \cdots a_n^{b_n}.$$

**Lời giải.** Do $y = \ln x$ đồng biến trên $(0; +\infty)$ nên $\ln a_1 \le \ln a_2 \le \dots \le \ln a_n$. Áp dụng bất đẳng thức hoán vị cho hai dãy $(\ln a_i)$ và $(b_i)$:
$$b'_1 \ln a_1 + \dots + b'_n \ln a_n \le b_1 \ln a_1 + \dots + b_n \ln a_n \iff a_1^{b'_1} \cdots a_n^{b'_n} \le a_1^{b_1} \cdots a_n^{b_n}.$$

### Bài toán 7
Cho ba dãy số thỏa mãn $1 < a_1 \le a_2 \le \dots \le a_n$, $0 < b_1 \le b_2 \le \dots \le b_n$, $0 < c_1 \le c_2 \le \dots \le c_n$. Với $(b'_1, \dots, b'_n)$ và $(c'_1, \dots, c'_n)$ là các hoán vị tùy ý, chứng minh:
$$a_1^{b'_1 c'_1} a_2^{b'_2 c'_2} \cdots a_n^{b'_n c'_n} \le a_1^{b_1 c_1} a_2^{b_2 c_2} \cdots a_n^{b_n c_n}.$$

**Lời giải.** Ta có ba dãy dương đơn điệu tăng $0 < \ln a_1 \le \dots \le \ln a_n$, $0 < b_1 \le \dots \le b_n$, $0 < c_1 \le \dots \le c_n$. Áp dụng bất đẳng thức hoán vị mở rộng:
$$\sum_{i=1}^n b'_i c'_i \ln a_i \le \sum_{i=1}^n b_i c_i \ln a_i \iff a_1^{b'_1 c'_1} \cdots a_n^{b'_n c'_n} \le a_1^{b_1 c_1} \cdots a_n^{b_n c_n}.$$

### Bài toán 8
Cho $\triangle ABC$ với các đường cao $h_a, h_b, h_c$, trung tuyến $m_a, m_b, m_c$ và phân giác $l_a, l_b, l_c$. Với $(m'_a, m'_b, m'_c)$ và $(l'_a, l'_b, l'_c)$ là các hoán vị tùy ý, chứng minh:
$$h_a m'_a l'_a + h_b m'_b l'_b + h_c m'_c l'_c \le h_a m_a l_a + h_b m_b l_b + h_c m_c l_c.$$

**Lời giải.** Giả sử $a \ge b \ge c$. Khi đó $h_a \le h_b \le h_c$, $m_a \le m_b \le m_c$ và $l_a \le l_b \le l_c$. Áp dụng bất đẳng thức hoán vị mở rộng cho ba dãy dương này ta có đpcm.

### Bài toán 9
Cho dãy góc $0 < \alpha_1 \le \alpha_2 \le \dots \le \alpha_n < \frac{\pi}{2}$. Chứng minh:
$$\alpha_1 \frac{\sin\alpha_2}{\cos\alpha_3} + \alpha_2 \frac{\sin\alpha_3}{\cos\alpha_4} + \dots + \alpha_{n-1}\frac{\sin\alpha_n}{\cos\alpha_1} + \alpha_n\frac{\sin\alpha_1}{\cos\alpha_2} \le \alpha_1\tan\alpha_1 + \alpha_2\tan\alpha_2 + \dots + \alpha_n\tan\alpha_n.$$

**Lời giải.** Trên $\left(0; \frac{\pi}{2}\right)$, hàm $\sin x$ đồng biến và $\cos x$ nghịch biến nên ta có ba dãy dương tăng:
$$0 < \alpha_1 \le \dots \le \alpha_n, \quad 0 < \sin\alpha_1 \le \dots \le \sin\alpha_n, \quad 0 < \frac{1}{\cos\alpha_1} \le \dots \le \frac{1}{\cos\alpha_n}.$$
Áp dụng bất đẳng thức hoán vị mở rộng ta thu được ngay bất đẳng thức cần chứng minh.

## Tài liệu tham khảo

1. Nguyễn Văn Mậu – Trần Nam Dũng (2018), *Chuyên đề chọn lọc tổ hợp và toán rời rạc*, NXBGD Việt Nam.
2. Nguyễn Văn Mậu (2013), *Bất đẳng thức, định lý và áp dụng*, NXBGD Việt Nam.
3. Titu Andreescu (2001), *A Path to Combinatorics for Undergraduates*.
4. Vlad Matei – Elizabeth Reiland (1998), *Combinatorial Problems*.
