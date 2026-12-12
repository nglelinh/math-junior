---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Giải bài toán 50 & Đề bài toán 52"
slug: "12-du-lich-the-gioi-qua-cac-bai-toan-hay-50"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu (Hà Nội)"
issue: 521
month: 11
year: 2020
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/521/12-du-lich-the-gioi-qua-cac-bai-toan-hay-50/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

### Giải Bài toán 50

*Như Hoàng (Hà Nội)*

**Bài toán 50 (Moscow Mathematical Olympiad 1941).** *Tìm các số nguyên $a, b, c$ phân biệt khác $0$ sao cho đa thức bậc $4$ (với hệ số nguyên)*
$$x(x-a)(x-b)(x-c) + 1$$
*có thể viết thành tích của hai đa thức với hệ số nguyên.*

**Lời giải.** Một đa thức bậc $4$ có thể phân tích thành tích của hai đa thức hệ số nguyên theo hai trường hợp:

- **TH1:** Tích một đa thức bậc nhất và một đa thức bậc ba:
$$x(x-a)(x-b)(x-c) + 1 = (x+p)(x^3 + qx^2 + rx + s) \quad (1).$$
Thay $x \in \{0,\; a,\; b,\; c\}$ vào $(1)$ và chú ý $1 = 1 \cdot 1 = (-1)(-1)$, suy ra trong $4$ số $p,\; a+p,\; b+p,\; c+p$ có ít nhất hai số bằng nhau (cùng bằng $1$ hoặc $-1$), dẫn đến hai trong các số $0, a, b, c$ bằng nhau — mâu thuẫn với giả thiết $a, b, c$ phân biệt khác $0$.

- **TH2:** Tích hai tam thức bậc hai:
$$x(x-a)(x-b)(x-c) + 1 = (x^2 + px + q)(x^2 + rx + s) \quad (2).$$
Tại $4$ giá trị $x \in \{0,\; a,\; b,\; c\}$, hai tam thức $x^2+px+q$ và $x^2+rx+s$ đều nhận giá trị $1$ hoặc $-1$. Vì tam thức bậc hai $x^2+px+q$ không thể nhận cùng một giá trị $\alpha$ tại $3$ điểm phân biệt, nên trong $4$ điểm trên có đúng $2$ điểm cho giá trị $1$ và $2$ điểm cho giá trị $-1$.

  - **Trường hợp 2a:** Giả sử $x = 0, x = a$ cho giá trị $1$ và $x = b, x = c$ cho giá trị $-1$. Ta có hệ:
  $$\begin{cases} q = 1 \\ a^2 + pa = 0 \\ b^2 + pb = -2 \\ c^2 + pc = -2. \end{cases}$$
  Từ phương trình thứ hai (với $a \neq 0$) suy ra $p = -a$. Trừ hai phương trình cuối:
  $$(b^2 - c^2) - a(b - c) = 0 \Leftrightarrow (b-c)(b+c-a) = 0 \Leftrightarrow a = b + c \quad (\text{do } b \neq c).$$
  Thay vào $b^2 - ab = -2 \Leftrightarrow b(b-a) = -2 \Leftrightarrow bc = 2$, suy ra $(b, c) \in \{(1, 2),\; (2, 1),\; (-1, -2),\; (-2, -1)\}$ và $a = b+c$. Do tính đối xứng giữa $a, b, c$, các bộ $\{a, b, c\}$ thu được là $\{1, 2, 3\}$ và $\{-1, -2, -3\}$, ứng với:
  $$x(x-1)(x-2)(x-3) + 1 = (x^2-3x+1)^2, \quad x(x+1)(x+2)(x+3) + 1 = (x^2+3x+1)^2.$$

  - **Trường hợp 2b:** Giả sử $x = 0, x = a$ cho giá trị $-1$ và $x = b, x = c$ cho giá trị $1$. Ta có hệ:
  $$\begin{cases} q = -1 \\ a^2 + pa - 1 = -1 \\ b^2 + pb - 1 = 1 \\ c^2 + pc - 1 = 1. \end{cases}$$
  Giải tương tự, ta được $p = -a$, $a = b+c$ và $bc = -2$, dẫn tới các bộ $\{a, b, c\}$ là $\{-1, 1, 2\}$ và $\{-2, -1, 1\}$, ứng với:
  $$x(x-1)(x-2)(x+1) + 1 = (x^2-x+1)^2, \quad x(x+1)(x-1)(x+2) + 1 = (x^2+x-1)^2.$$

*Nhận xét:* Các bạn có lời giải đúng: Nguyễn Thiên Lý (THPT chuyên Nguyễn Quang Diêu, Đồng Tháp), Đào Quang Anh (THCS Archimedes Đông Anh, Hà Nội), Nguyễn Thị Mỹ Lệ (THPT chuyên Quốc học Huế, Thừa Thiên Huế).

---

### Bài tập đề nghị — Bài toán 52

*Khánh Hữu (Hà Nội)*

**Bài toán 52.** *Chứng minh rằng với các số thực $a_1, a_2, \dots, a_n$ tùy ý, bất đẳng thức sau luôn đúng:*
$$\sqrt{a_1^2 + (1-a_2^2)} + \sqrt{a_2^2 + (1-a_3^2)} + \dots + \sqrt{a_{n-1}^2 + (1-a_n^2)} + \sqrt{a_n^2 + (1-a_1^2)} \ge \frac{n\sqrt{2}}{2}.$$
*Dấu đẳng thức xảy ra khi nào?*

*(Hạn gửi lời giải về Tòa soạn: trước ngày 30/11/2020.)*
