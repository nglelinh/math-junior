---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp số 565 & Bài toán tổ hợp"
slug: "14-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Trần Minh Vũ"
issue: 569
month: 11
year: 2024
magazine_pages: "47, 45"
lang: vi
permalink: /thtt/569/14-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/photos/sec-sailam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

### Giải đáp: Bài toán về số phức *(Đề đăng trên TH&TT số 565, tháng 7/2024)*

**Phân tích sai lầm.** Bạn Ngọc Lan chứng minh được $1 \le P \le 15$ nhưng không kiểm tra điều kiện xảy ra dấu bằng, nên chưa thể kết luận GTLN, GTNN của $P = |i(\overline{z} + 1) - w|$. Thật vậy, với các giả thiết $|w| = 6$, $|i\overline{z} - w| = 10$ và $z \cdot w \in \mathbb{R}$, đánh giá trực tiếp bằng bất đẳng thức tam giác cho thấy $P$ không thể nhỏ tới $1$ (bạn Lan đã bỏ qua ràng buộc liên kết giữa $z$ và $w$).

**Lời giải đúng.** Đặt $w = a + bi$, $z = x + yi$ ($a, b, x, y \in \mathbb{R}$). Giả thiết:
$$\begin{cases} |w| = 6 \\ |iw - \overline{z}| = 10 \\ z \cdot w \in \mathbb{R} \end{cases} \Leftrightarrow \begin{cases} a^2 + b^2 = 36 \\ (-x - b)^2 + (a + y)^2 = 100 \\ ay + bx = 0 \end{cases} \Leftrightarrow \begin{cases} a^2 + b^2 = 36 \\ x^2 + y^2 = 64 \\ ay + bx = 0 \end{cases} \quad \text{(I)}.$$
Khi đó $|i\overline{z} - w| = |i(x - iy) - a - bi| = \sqrt{(y - a)^2 + (x - b)^2} = \sqrt{a^2 + b^2 + x^2 + y^2 - 2ay - 2bx} = 10$.

- **Tìm GTLN:** $P = |(i\overline{z} - w) + i| \le |i\overline{z} - w| + |i| = 11$.
  Dấu bằng xảy ra khi tồn tại $\alpha \ge 0$ sao cho $i\overline{z} - w = \alpha i \Leftrightarrow \begin{cases} y = a \\ x = b + \alpha. \end{cases}$
  Thế vào (I) thu được $\alpha^2 = 100 \Rightarrow \alpha = 10$, $b\alpha = -36 \Rightarrow b = -\dfrac{18}{5}$, $a = \pm\dfrac{24}{5}$, $x = \dfrac{32}{5}$, $y = a = \pm\dfrac{24}{5}$.
  Vậy $M = \max P = 11$, đạt tại $w = \pm\dfrac{24}{5} - \dfrac{18}{5}i$, $z = \dfrac{32}{5} \pm \dfrac{24}{5}i$.

- **Tìm GTNN:** $P = |(i\overline{z} - w) + i| \ge \big||i\overline{z} - w| - |i|\big| = 9$.
  Dấu bằng xảy ra khi tồn tại $\beta \le 0$ sao cho $i\overline{z} - w = \beta i \Leftrightarrow \begin{cases} y = a \\ x = b + \beta. \end{cases}$
  Thế vào (I) thu được $\beta = -10$, $b = \dfrac{18}{5}$, $a = \pm\dfrac{24}{5}$, $x = -\dfrac{32}{5}$, $y = \pm\dfrac{24}{5}$.
  Vậy $m = \min P = 9$, đạt tại $w = \pm\dfrac{24}{5} + \dfrac{18}{5}i$, $z = -\dfrac{32}{5} \pm \dfrac{24}{5}i$.

Do đó $M - m = 2 \in \left(\dfrac{1}{2}; 3\right)$. **Chọn đáp án A.**

*Nhận xét (KIHIVI):* Bạn Nguyễn Hùng Cường (TX. An Nhơn, Bình Định) đã phát hiện đúng sai lầm và giải chính xác.

---

### Bài toán mới: Bài toán tổ hợp! *(Đăng ở trang 45)*

**Đề bài.** Có $6$ học sinh gồm $2$ bạn lớp 12A, $2$ bạn lớp 12B và $2$ bạn lớp 12C được phân công ngẫu nhiên vào $3$ phòng phỏng vấn, mỗi phòng $2$ học sinh. Tính xác suất để không có hai học sinh cùng lớp nào ở chung phòng.
- **A.** $\dfrac{4}{5}$ &emsp; **B.** $\dfrac{8}{15}$ &emsp; **C.** $\dfrac{2}{5}$ &emsp; **D.** $\dfrac{2}{3}$

Hai học sinh trình bày hai lời giải với hai đáp số khác nhau:

- **Lời giải 1:** Xếp $6$ người vào $6$ vị trí trong $3$ phòng nên $n(\Omega) = 6! = 720$. Chọn lần lượt từng vị trí sao cho hai người trong cùng phòng khác lớp:
  - Phòng 1: $6 \times 4$ cách.
  - Phòng 2: $4 \times 2$ cách.
  - Phòng 3: $2 \times 1$ cách.
  Suy ra $n(A) = 6 \cdot 4 \cdot 4 \cdot 2 \cdot 2 \cdot 1 = 384$, nên $P(A) = \dfrac{384}{720} = \dfrac{8}{15}$ (**Chọn B**).

- **Lời giải 2:** Xếp lần lượt từng nhóm $2$ người vào $3$ phòng, nên $n(\Omega) = C_6^2 \cdot C_4^2 \cdot C_2^2 = 90$.
  - Phòng 1: $C_6^2 - 3 = 12$ cách (loại $3$ cặp cùng lớp).
  - Phòng 2: $C_4^2 - 1 = 5$ cách (loại $1$ cặp cùng lớp trong $4$ người còn lại).
  - Phòng 3: $1$ cách.
  Suy ra $n(A) = 12 \cdot 5 = 60$, nên $P(A) = \dfrac{60}{90} = \dfrac{2}{3}$ (**Chọn D**).

**Câu hỏi:** *Trong hai lời giải trên, lời giải nào sai và sai ở đâu?*
— *Trần Minh Vũ (GV THPT Trần Cao Vân, Gia Lai)*
