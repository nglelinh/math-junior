---
layout: thtt_article
title: "Sai lầm ở đâu? (Giải đáp kỳ 565 – Bài toán tổ hợp)"
slug: "sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Kihivi – Trần Minh Vũ"
issue: 569
month: 11
year: 2024
magazine_pages: "47, 45"
pages: "47, 45"
lang: vi
permalink: /thtt/569/sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Bài toán về số phức (Kỳ 565, tháng 7/2024)

*— Kihivi*

**Phân tích sai lầm.** Bạn Ngọc Lan đã chứng minh được $1 \le P \le 15$ nhưng chưa chỉ ra dấu bằng xảy ra khi nào, nên chưa thể kết luận GTLN và GTNN của $P = |i(\overline{z} + 1) - w|$. Thậm chí ta còn có thể đánh giá sai lệch: nếu chỉ tách sơ lược $|i\overline{z} - w + i|$, cần chú ý điều kiện liên kết giữa $z$ và $w$; do đó lời giải của bạn Ngọc Lan là sai.

**Lời giải đúng.** Đặt $w = a + bi,\ z = x + yi$ ($a, b, x, y \in \mathbb{R}$). Từ giả thiết $|w| = 6$, $|iw - \overline{z}| = 10$ và $z\cdot w \in \mathbb{R}$, ta có hệ:
$$\begin{cases} a^2 + b^2 = 36 \\ (-x - b)^2 + (a + y)^2 = 100 \\ ay + bx = 0 \end{cases} \Leftrightarrow \begin{cases} a^2 + b^2 = 36 \\ x^2 + y^2 = 64 \\ ay + bx = 0 \end{cases} \quad (1).$$
Khi đó:
$$|i\cdot\overline{z} - w| = |i(x - iy) - a - bi| = \sqrt{(-a + y)^2 + (-b + x)^2} = \sqrt{a^2 + b^2 + x^2 + y^2 - 2ay - 2bx} = 10.$$

- **Tìm GTLN $M$:** Ta có $P = |(i\cdot\overline{z} - w) + i| \le |i\cdot\overline{z} - w| + |i| = 11$.
  Dấu bằng xảy ra khi tồn tại $\alpha \ge 0$ sao cho $i\cdot\overline{z} - w = \alpha i \Leftrightarrow y = a,\ x = b + \alpha$. Thế vào $(1)$:
  $$\begin{cases} a^2 + b^2 = 36 \\ \alpha^2 = 100 \\ b\alpha = -36 \end{cases} \Leftrightarrow \alpha = 10,\ b = -\frac{18}{5},\ a = \pm\frac{24}{5} \Rightarrow x = \frac{32}{5},\ y = \pm\frac{24}{5}.$$
  Vậy $M = \max P = 11$, đạt tại $w = \dfrac{24}{5} - \dfrac{18}{5}i,\ z = \dfrac{32}{5} + \dfrac{24}{5}i$ hoặc $w = -\dfrac{24}{5} - \dfrac{18}{5}i,\ z = \dfrac{32}{5} - \dfrac{24}{5}i$.

- **Tìm GTNN $m$:** Ta có $P = |(i\cdot\overline{z} - w) + i| \ge \big||i\cdot\overline{z} - w| - |i|\big| = 9$.
  Dấu bằng xảy ra khi tồn tại $\beta \le 0$ sao cho $i\cdot\overline{z} - w = \beta i \Leftrightarrow y = a,\ x = b + \beta$. Thế vào $(1)$:
  $$\begin{cases} a^2 + b^2 = 36 \\ \beta^2 = 100 \\ b\beta = -36 \end{cases} \Leftrightarrow \beta = -10,\ b = \frac{18}{5},\ a = \pm\frac{24}{5} \Rightarrow x = -\frac{32}{5},\ y = \pm\frac{24}{5}.$$
  Vậy $m = \min P = 9$, đạt tại $w = \dfrac{24}{5} + \dfrac{18}{5}i,\ z = -\dfrac{32}{5} + \dfrac{24}{5}i$ hoặc $w = -\dfrac{24}{5} + \dfrac{18}{5}i,\ z = -\dfrac{32}{5} - \dfrac{24}{5}i$.

Suy ra $M - m = 2 \in \left(\dfrac{1}{2}; 3\right)$. **Chọn đáp án A.**

*Nhận xét:* Hoan nghênh bạn Nguyễn Hùng Cường (Bình Định) đã phát hiện sai lầm và đưa ra lời giải đúng.

## Đề kỳ này: Bài toán tổ hợp!

*— Trần Minh Vũ (GV THPT Trần Cao Vân, Gia Lai)*

Trong một đợt thi thử tốt nghiệp THPT có bài toán:

*Có $6$ học sinh gồm $2$ học sinh lớp 12A, $2$ học sinh lớp 12B và $2$ học sinh lớp 12C của trường THPT X tham gia kỳ phỏng vấn tuyển sinh của trường đại học Y. Các học sinh được phân công ngẫu nhiên vào $3$ phòng, mỗi phòng $2$ học sinh. Xác suất để không có hai học sinh cùng lớp nào ở cùng một phòng bằng:*
**A.** $\dfrac{4}{5}$ · **B.** $\dfrac{8}{15}$ · **C.** $\dfrac{2}{5}$ · **D.** $\dfrac{2}{3}$.

Hai học sinh trình bày hai lời giải cho kết quả khác nhau:

- **Lời giải 1:** Xếp $6$ người vào $3$ phòng có $6$ vị trí nên $n(\Omega) = 6! = 720$.
  - Bước 1: Chọn $1$ người vào phòng $1$: $6$ cách.
  - Bước 2: Chọn người thứ $2$ vào phòng $1$ (khác lớp người đầu): $4$ cách.
  - Bước 3: Chọn $1$ người vào phòng $2$ trong $4$ người còn lại: $4$ cách.
  - Bước 4: Chọn người tiếp theo vào phòng $2$ (khác lớp người vừa chọn): $2$ cách.
  - Bước 5: Xếp $2$ người còn lại vào phòng $3$: $2$ cách.
  Suy ra $n(A) = 6\cdot 4\cdot 4\cdot 2\cdot 2\cdot 1 = 384 \Rightarrow P(A) = \dfrac{384}{720} = \dfrac{8}{15}$. Chọn B.

- **Lời giải 2:** Lần lượt chọn từng cặp $2$ người vào $3$ phòng nên $n(\Omega) = C_6^2\cdot C_4^2\cdot C_2^2 = 90$.
  - Bước 1: Chọn $2$ người khác lớp vào phòng $1$: $C_6^2 - 3 = 12$ cách.
  - Bước 2: Trong $4$ người còn lại có $1$ cặp cùng lớp nên chọn $2$ người khác lớp vào phòng $2$: $C_4^2 - 1 = 5$ cách.
  - Bước 3: $2$ người còn lại vào phòng $3$: $1$ cách.
  Suy ra $n(A) = 12\cdot 5 = 60 \Rightarrow P(A) = \dfrac{60}{90} = \dfrac{2}{3}$. Chọn D.

*Theo các em, trong hai lời giải trên, lời giải nào sai và vì sao?*
