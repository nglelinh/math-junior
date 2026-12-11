---
layout: thtt_article
title: "Một tiêu chuẩn chia hết"
slug: "02-mot-tieu-chuan-chia-het"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Bốn, Nguyễn Lê Hiếu (Đà Nẵng)"
issue: 291
month: "09"
year: 2001
magazine_pages: "2"
pages: "2"
lang: vi
permalink: /thtt/291/02-mot-tieu-chuan-chia-het/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/291/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Trong SGK lớp 6 các bạn đã biết dấu hiệu chia hết cho số $p$ bằng $2, 5, 3, 9$ và thêm nữa là $7, 11$. Liệu có cách nào khác nữa để nhận biết việc chia hết của một số tự nhiên $N$ cho một số lẻ $p$ không? Xin nêu ra ở đây một tiêu chuẩn chia hết cho số lẻ $p$ không là bội của $5$ trong hệ thập phân, nghĩa là $p$ có dạng $p = 10s + r$ với $r$ bằng $1, 3, 7, 9$.

### 1. Bổ đề

Với mỗi số $p = 10s + r$ với $r$ bằng $1, 3, 7, 9$ có thể chọn được số $k$ (phụ thuộc vào $s, r$) sao cho $10k + 1$ là bội của $p$, nghĩa là $(10k + 1) \vdots p$.

*Thực vậy:*
- Với $p = 10s + 1$ ta chọn $k = s + pt$ ($t \in \mathbb{Z}$) thì $10k + 1 = 10(s + pt) + 1 = 10pt + 10s + 1 = p(10t + 1)$.
- Với $p = 10s + 3$ ta chọn $k = 7s + 2 + pt$ ($t \in \mathbb{Z}$) thì $10k + 1 = 10(7s + 2 + pt) + 1 = 10pt + 7(10s + 3) = p(10t + 7)$.
- Với $p = 10s + 7$ ta chọn $k = 3s + 2 + pt$ ($t \in \mathbb{Z}$) thì $10k + 1 = 10(3s + 2 + pt) + 1 = 10pt + 3(10s + 7) = p(10t + 3)$.
- Với $p = 10s + 9$ ta chọn $k = 9s + 8 + pt$ ($t \in \mathbb{Z}$) thì $10k + 1 = 10(9s + 8 + pt) + 1 = 10pt + 9(10s + 9) = p(10t + 9)$.

Sử dụng bổ đề có thể đưa ra tiêu chuẩn chia hết sau đây.

### 2. Định lí

*Số tự nhiên $N = 10x + a$ chia hết cho số lẻ $p = 10s + r$ với $r$ bằng $1, 3, 7, 9$ khi và chỉ khi số $x - ka$ chia hết cho $p$, trong đó $k$ là số thỏa mãn $10k + 1$ chia hết cho $p$ (số $k$ chọn được theo bổ đề trên).*

*Chứng minh.* Giả sử $10k + 1 = pv$ theo bổ đề. Ta có $N = 10x + a$ bằng $10(x - ka) + 10ka + a = 10(x - ka) + a(10k + 1) = 10(x - ka) + pva$.

Vì $(10, p) = 1$ nên từ $N = 10(x - ka) + pva$ suy ra $N \vdots p \iff (x - ka) \vdots p$ (đpcm).

### 3. Tìm dấu hiệu chia hết

Có thể áp dụng tiêu chuẩn chia hết trên để tìm dấu hiệu chia hết cho các số $p$ cụ thể. Muốn tính toán đỡ phức tạp ta chọn số $k$ sao cho $|k|$ là nhỏ nhất.

Để tiện dụng trong bảng dưới đây đã tính số $k$ mà $10k + 1$ chia hết cho số lẻ $p \le 81$ và $p$ không là bội $5$. Nếu $p$ là số nguyên tố thì được in đậm.

| $p$ | **3** | **7** | 9 | **11** | **13** | **17** | **19** | 21 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $k$ | $-1$ | $2$ | $-1$ | $1$ | $-4$ | $5$ | $-2$ | $2$ |

| $p$ | **23** | 27 | **29** | **31** | 33 | **37** | 39 | **41** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $k$ | $-7$ | $8$ | $-3$ | $3$ | $-10$ | $11$ | $-4$ | $4$ |

| $p$ | **43** | **47** | 49 | 51 | **53** | 57 | **59** | **61** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $k$ | $-13$ | $14$ | $-5$ | $5$ | $-16$ | $17$ | $-6$ | $6$ |

| $p$ | 63 | **67** | 69 | **71** | **73** | 77 | **79** | 81 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $k$ | $-19$ | $20$ | $-7$ | $7$ | $-22$ | $23$ | $-8$ | $8$ |

Ta hãy áp dụng định lí trên để thử kiểm tra vài dấu hiệu chia hết đã biết.

- **Với $p = 3$ hay $p = 9$** thì $N = \overline{a_1 a_2 \dots a_t} \vdots 3$ (hay $N \vdots 9$) $\iff (a_1 + a_2 + \dots + a_t) \vdots 3$ (hay $\vdots 9$).
- **Dấu hiệu chia hết cho $7$:** $N = (10x + a) \vdots 7 \iff M = (x - 2a) \vdots 7$.
  - *Ví dụ:* $N = 4852463$, $M_1 = 485246 - 6 = 485240$, $M_2 = 48524$, $M_3 = 4852 - 8 = 4844$, $M_4 = 484 - 8 = 476$, $M_5 = 47 - 12 = 35 \vdots 7$. Vậy $4852463$ chia hết cho $7$.
  - $N = 6852463$. Tính $M_5 = 67 - 12 = 45 = 6 \cdot 7 + 3$ *(chú ý: $M_1 = 685240$, $M_2 = 68524$, $M_3 = 6844$, $M_4 = 676$, $M_5 = 67 - 12 = 55 = 7 \cdot 7 + 6$)*. Vậy $6852463$ không chia hết cho $7$.
- **Với $p = 11$** thì $N = \overline{a_1 a_2 \dots a_t} \vdots 11 \iff (a_1 - a_2 + a_3 - \dots + (-1)^{t-1} a_t) \vdots 11$ vì $M = \overline{a_1 \dots a_{t-1}} - a_t$; $M_1 = \overline{a_1 \dots a_{t-2}} - (a_{t-1} - a_t)$; v.v...
- **Dấu hiệu chia hết cho $13, 17$:** Số $N = 10x + a$ chia hết cho $13$ (hoặc $17$) khi và chỉ khi số $M = x + 4a$ (hoặc $M = x - 5a$) chia hết cho $13$ (hoặc $17$).

Mời các bạn trao đổi thêm về vấn đề này.
