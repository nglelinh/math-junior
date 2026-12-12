---
layout: thtt_article
title: "Bài toán về giá trị lớn nhất, giá trị nhỏ nhất của hàm số có chứa dấu giá trị tuyệt đối"
slug: "bai-toan-ve-gtln-gtnn-cua-ham-so-co-chua-dau-gia-tri-tuyet-doi"
section: "Diễn đàn Dạy học Toán"
author: "Lê Tài Thắng (GV THPT Yên Phong 1, Bắc Ninh)"
issue: 569
month: 11
year: 2024
magazine_pages: "14–17"
pages: "14–17"
lang: vi
permalink: /thtt/569/bai-toan-ve-gtln-gtnn-cua-ham-so-co-chua-dau-gia-tri-tuyet-doi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn Dạy học Toán">
</figure>

*(Kỳ 1)*

Bài toán giá trị lớn nhất (GTLN), giá trị nhỏ nhất (GTNN) của hàm số chứa dấu giá trị tuyệt đối là nội dung trọng tâm của Giải tích lớp 12 theo Chương trình Toán 2018 và xuất hiện thường xuyên ở các câu vận dụng cao trong đề thi THPT Quốc gia cũng như thi học sinh giỏi. Bài viết trình bày hệ thống kiến thức chuẩn bị và các kỹ thuật xử lí dạng toán GTLN, GTNN của hàm số $y = |f(x)|$ có tham số.

## I. Kiến thức chuẩn bị

**1. Định nghĩa.** Cho hàm số $y = f(x)$ xác định trên tập $D$.
- Số $M$ là GTLN của $f(x)$ trên $D$ nếu $f(x) \le M,\ \forall x \in D$ và tồn tại $x_0 \in D$ sao cho $f(x_0) = M$. Kí hiệu: $M = \max_D f(x)$.
- Số $m$ là GTNN của $f(x)$ trên $D$ nếu $f(x) \ge m,\ \forall x \in D$ và tồn tại $x_0 \in D$ sao cho $f(x_0) = m$. Kí hiệu: $m = \min_D f(x)$.

**2. Định lí.** Hàm số liên tục trên một đoạn thì luôn đạt GTLN và GTNN trên đoạn ấy.

**3. Quy trình tìm GTLN, GTNN trên đoạn $[a; b]$.**
- *Bước 1:* Tính $f'(x)$.
- *Bước 2:* Tìm các điểm $x_i \in (a; b)$ mà $f'(x_i) = 0$ hoặc $f'(x_i)$ không xác định.
- *Bước 3:* Tính các giá trị $f(a), f(x_i), f(b)$.
- *Bước 4:* So sánh để xác định $M = \max_{[a; b]} f(x)$ và $m = \min_{[a; b]} f(x)$.

**Chú ý.**
1) Nếu $y = f(x)$ đồng biến trên $[a; b]$ thì $\max_{[a; b]} f(x) = f(b)$ và $\min_{[a; b]} f(x) = f(a)$.
2) Nếu $y = f(x)$ nghịch biến trên $[a; b]$ thì $\max_{[a; b]} f(x) = f(a)$ và $\min_{[a; b]} f(x) = f(b)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-05-dong-nghich-bien.svg' | relative_url }}" alt="Đồ thị hàm số đồng biến và nghịch biến trên đoạn [a; b]">
  <figcaption>Minh họa GTLN, GTNN của hàm đơn điệu trên đoạn $[a; b]$.</figcaption>
</figure>

**4. Tìm GTLN, GTNN của hàm số $y = |f(x)|$ liên tục trên đoạn $[a; b]$.**

Giả sử $M = \max_{[a; b]} f(x)$ và $m = \min_{[a; b]} f(x)$. Dựa vào phép biến đổi đồ thị từ $y = f(x)$ sang $y = |f(x)|$ (giữ nguyên phần phía trên $Ox$, lấy đối xứng phần phía dưới $Ox$ qua $Ox$), ta phân $3$ trường hợp:
- **TH1:** $M\cdot m \le 0 \Rightarrow \min_{[a; b]} y = 0$ và $\max_{[a; b]} y = \max\{M; -m\}$.
- **TH2:** $m > 0 \Rightarrow \min_{[a; b]} y = m$ và $\max_{[a; b]} y = M$.
- **TH3:** $M < 0 \Rightarrow \min_{[a; b]} y = |M| = -M$ và $\max_{[a; b]} y = -m$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-05-bien-doi-do-thi.svg' | relative_url }}" alt="Ba trường hợp phép biến đổi đồ thị hàm số y = |f(x)|">
  <figcaption>Ba trường hợp xác định GTLN, GTNN của $y = |f(x)|$ trên $[a; b]$.</figcaption>
</figure>

**Kết luận.** Với $f(x)$ liên tục trên $[a; b]$ có GTLN là $M$ và GTNN là $m$:
$$\max_{[a; b]} |f(x)| = \max\{|M|; |m|\}, \qquad \min_{[a; b]} |f(x)| = \begin{cases} \min\{|M|; |m|\} & \text{khi } M\cdot m > 0, \\ 0 & \text{khi } M\cdot m \le 0. \end{cases}$$

**5. Công thức bổ trợ.**
1) Với mọi số thực $a, b$:
$$\max\{|a|; |b|\} = \frac{|a + b| + |a - b|}{2} \quad \text{(I)}, \qquad \min\{|a|; |b|\} = \frac{\big||a + b| - |a - b|\big|}{2} \quad \text{(II)}.$$
*Chứng minh (I):* Không mất tính tổng quát giả sử $|a| \ge |b|$, khi đó $\max\{|a|; |b|\} = |a|$ và $(a + b)(a - b) = a^2 - b^2 \ge 0$, nên
$$(|a + b| + |a - b|)^2 = (a + b)^2 + (a - b)^2 + 2(a + b)(a - b) = 4a^2 \Rightarrow \frac{|a + b| + |a - b|}{2} = |a|.$$
Công thức (II) chứng minh tương tự.
2) Bất đẳng thức $|a| + |b| \ge |a + b|$, dấu bằng xảy ra khi và chỉ khi $ab \ge 0$.

## II. Một số dạng toán

### Dạng 1: Bài toán liên quan đến GTLN, GTNN của hàm số $y = |f(x)|$

**Câu 1.** *Gọi $S$ là tập hợp tất cả các giá trị thực của tham số $m$ sao cho GTLN của $y = f(x) = |x^3 - 3x + m|$ trên $[0; 3]$ bằng $16$. Tổng các phần tử của $S$ bằng:*
**A.** $-16$ · **B.** $16$ · **C.** $-12$ · **D.** $-2$.

*Lời giải.*
- **Cách 1 (Dùng định nghĩa):**
  Điều kiện $\max_{[0; 3]} |x^3 - 3x + m| = 16$ đòi hỏi $-16 \le x^3 - 3x + m \le 16,\ \forall x \in [0; 3]$, tương đương:
  $$\max_{[0; 3]} (-x^3 + 3x - 16) \le m \le \min_{[0; 3]} (-x^3 + 3x + 16).$$
  Vì $-x^3 + 3x + 16 = (-x^2 - 3x - 6)(x - 3) - 2 \ge -2$ và $-x^3 + 3x - 16 = -(x - 1)^2(x + 2) - 14 \le -14$ trên $[0; 3]$, ta thu được $-14 \le m \le -2$ $(1)$.
  Để dấu bằng đạt tại ít nhất một điểm thuộc $[0; 3]$ thì một trong hai phương trình $x^3 - 3x + m = \pm 16$ phải có nghiệm trên $[0; 3]$, tức $m \ge -2$ hoặc $m \le -14$ $(2)$.
  Kết hợp $(1)$ và $(2)$ được $m = -2$ hoặc $m = -14$. Tổng bằng $-16$. **Chọn A.**

- **Cách 2 (Dùng công thức $\max$):**
  Đặt $g(x) = x^3 - 3x + m$ trên $[0; 3]$. Ta có $g'(x) = 3x^2 - 3 = 0 \Leftrightarrow x = 1$ (nhận) hoặc $x = -1$ (loại).
  Tính $g(0) = m,\ g(1) = m - 2,\ g(3) = m + 18 \Rightarrow \max_{[0; 3]} g = m + 18,\ \min_{[0; 3]} g = m - 2$.
  Áp dụng công thức (I):
  $$\max_{[0; 3]} f(x) = \max\{|m - 2|; |m + 18|\} = \frac{|2m + 16| + 20}{2} = 16 \Leftrightarrow |m + 8| = 6 \Leftrightarrow \left[\begin{array}{l} m = -2 \\ m = -14. \end{array}\right.$$

**Câu 2.** *Gọi $S$ là tập các giá trị nguyên của $m$ để GTLN của $y = |x^3 - x^2 + (m^2 + 1)x + 2m - 4|$ trên $[0; 1]$ không vượt quá $32$. Số phần tử của $S$ là:*
**A.** $12$ · **B.** $13$ · **C.** $14$ · **D.** $15$.

*Lời giải.* Xét $f(x) = x^3 - x^2 + (m^2 + 1)x + 2m - 4$ trên $[0; 1]$. Ta có $f'(x) = 3x^2 - 2x + m^2 + 1 > 0,\ \forall x \in [0; 1]$, nên $f(x)$ đồng biến trên $[0; 1]$. Do đó:
$$f(0) = 2m - 4 \le f(x) \le m^2 + 2m - 3 = f(1) \Rightarrow \max_{[0; 1]} y = \max\{|2m - 4|; |m^2 + 2m - 3|\}.$$
Yêu cầu $\max_{[0; 1]} y \le 32$ tương đương:
$$\begin{cases} -32 \le 2m - 4 \le 32 \\ -32 \le m^2 + 2m - 3 \le 32 \end{cases} \Leftrightarrow \begin{cases} -14 \le m \le 18 \\ m^2 + 2m - 35 \le 0 \\ m^2 + 2m + 29 \ge 0 \end{cases} \Leftrightarrow -7 \le m \le 5.$$
Có $13$ giá trị nguyên của $m$. **Chọn B.**

**Câu 3.** *Cho hàm số $f(x) = |x^3 - 3x^2 + m|$. Có bao nhiêu số nguyên $m$ để $\min_{[1; 3]} f(x) \le 3$?*
**A.** $4$ · **B.** $10$ · **C.** $6$ · **D.** $11$.

*Lời giải.* Đặt $g(x) = x^3 - 3x^2 + m$ trên $[1; 3]$. Có $g'(x) = 3x^2 - 6x = 0 \Leftrightarrow x = 0$ hoặc $x = 2$.
Tính $g(1) = m - 2,\ g(2) = m - 4,\ g(3) = m \Rightarrow \max_{[1; 3]} g(x) = m$ và $\min_{[1; 3]} g(x) = m - 4$.
- Nếu $m(m - 4) \le 0 \Leftrightarrow 0 \le m \le 4$ thì $\min_{[1; 3]} f(x) = 0 \le 3$, nhận $m \in \{0, 1, 2, 3, 4\}$.
- Nếu $m(m - 4) > 0 \Leftrightarrow m < 0$ hoặc $m > 4$, thì theo (II):
  $$\min_{[1; 3]} f(x) = \min\{|m - 4|; |m|\} = \frac{\big||2m - 4| - 4\big|}{2} = \big||m - 2| - 2\big| \le 3.$$
  Suy ra $|m - 2| \le 5 \Leftrightarrow -3 \le m \le 7$. Kết hợp điều kiện được $m \in \{-3, -2, -1, 5, 6, 7\}$.

Tổng cộng có $11$ giá trị nguyên của $m$. **Chọn D.**

**Câu 4.** *Cho $f(x) = x^2 - 2x - 1$. Có bao nhiêu giá trị nguyên của $m$ để GTLN của $g(x) = |f^2(x) - 2f(x) + m|$ trên $[-1; 3]$ bằng $8$?*
**A.** $5$ · **B.** $4$ · **C.** $3$ · **D.** $2$.

*Lời giải.* Đặt $t = f(x) \Rightarrow t' = 2x - 2 = 0 \Leftrightarrow x = 1$; xét $h(t) = t^2 - 2t + m \Rightarrow h'(t) = 2t - 2 = 0 \Leftrightarrow t = 1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-05-bang-bien-thien.svg' | relative_url }}" alt="Bảng biến thiên của t = f(x) và h(t) trong Câu 4">
  <figcaption>Bảng biến thiên của $t = f(x)$ trên $[-1; 3]$ và $h(t)$ trên $[-2; 2]$.</figcaption>
</figure>

Từ hai bảng biến thiên suy ra $t \in [-2; 2]$ và $m - 1 \le h(t) \le m + 8$. Do đó:
$$\max_{[-1; 3]} g(x) = \max\{|m - 1|; |m + 8|\} = \frac{|2m + 7| + 9}{2} = 8 \Leftrightarrow |2m + 7| = 7 \Leftrightarrow \left[\begin{array}{l} m = 0 \\ m = -7. \end{array}\right.$$
Có $2$ giá trị nguyên của $m$ là $m = 0$ và $m = -7$. **Chọn D.**

*Chú ý:* Có thể sử dụng phương pháp ghép trục (ghép bảng biến thiên) để tìm miền giá trị của $g(x)$ nhanh hơn khi làm bài trắc nghiệm.

*(Kỳ sau đăng tiếp)*
