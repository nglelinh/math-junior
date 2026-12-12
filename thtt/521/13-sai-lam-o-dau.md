---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp số 517 & Có bao nhiêu tiếp tuyến?"
slug: "13-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Văn Xá"
issue: 521
month: 11
year: 2020
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/521/13-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

### Giải đáp: Tiếp tuyến phân biệt

*(Đề đăng trên TH&TT số 517, tháng 7 năm 2020 — KIHIVI)*

**Phân tích sai lầm.** Cách giải đã nêu ở số 517 mới chỉ là điều kiện cần, chưa phải điều kiện đủ.

**Lời giải đúng.** Cần bổ sung điều kiện đủ như sau: Ngược lại, với $-1 < b < -\dfrac{15}{16}$ thì phương trình $(1)$ có $4$ nghiệm phân biệt $p, q, r, s$. Giả sử tại hai điểm có hai hoành độ khác nhau $p, q$ nhưng hai tiếp tuyến trùng nhau, nghĩa là thỏa mãn hệ:
$$\begin{cases} -\dfrac{4}{3}p^3 + 3p^2 - 2p = -\dfrac{4}{3}q^3 + 3q^2 - 2q \\ p^4 - 2p^3 + p^2 - 1 = q^4 - 2q^3 + q^2 - 1 \end{cases}$$
$$\Leftrightarrow \begin{cases} \dfrac{4}{3}(p^3-q^3) - 3(p^2-q^2) + 2(p-q) = 0 \\ p^4 - q^4 - 2(p^3-q^3) + p^2 - q^2 = 0 \end{cases}$$
$$\Leftrightarrow \begin{cases} \dfrac{4}{3}(p^2+pq+q^2) - 3(p+q) + 2 = 0 \\ (p^3+q^3+p^2q+pq^2) - 2(p^2+pq+q^2) + p+q = 0. \end{cases}$$
Đặt $S = p+q,\; P = pq$ thì hệ trở thành:
$$\begin{cases} \dfrac{4}{3}(S^2-P) - 3S + 2 = 0 \\ (S^3-2PS) - 2(S^2-P) + S = 0 \end{cases} \Leftrightarrow \begin{cases} 4P = 4S^2 - 9S + 6 \\ 2S^3 - 4PS - 4S^2 + 4P + 2S = 0. \end{cases}$$
Thế $4P$ vào phương trình thứ hai:
$$2S^3 - (4S^2-9S+6)S - 4S^2 + (4S^2-9S+6) + 2S = 0 \Leftrightarrow -2S^3 + 4S^2 - 13S + 6 = 0 \Rightarrow S = 1,\; S = 2,\; S = \frac{3}{2}.$$
*(Lưu ý: với $-2S^3 + 4S^2 - 13S + 6$ hay phương trình tương ứng trong bài gốc: với $S = 1 \Rightarrow P = \dfrac{1}{4} \Rightarrow p = q = \dfrac{1}{2}$; với $S = 2 \Rightarrow P = 1 \Rightarrow p = q = 1$; với $S = \dfrac{3}{2} \Rightarrow P = \dfrac{3}{8}$.)*

Do $p \neq q$ nên chỉ nhận $S = \dfrac{3}{2},\; P = \dfrac{3}{8}$, tức là
$$(p, q) \in \left\{\left(\frac{3+\sqrt{3}}{4};\; \frac{3-\sqrt{3}}{4}\right),\; \left(\frac{3-\sqrt{3}}{4};\; \frac{3+\sqrt{3}}{4}\right)\right\}.$$
Vì $x = p,\; x = q$ là nghiệm của $(1)$ nên $x = \dfrac{3 \pm \sqrt{3}}{4}$ là nghiệm của $(1)$, từ $(1)$ suy ra $b = -\dfrac{61}{64}$.

Vậy điều kiện cần và đủ để từ $M(0; b) \in Oy$ kẻ được $4$ tiếp tuyến phân biệt đến đồ thị $(C)$ là
$$b \in \left(-1;\; -\frac{15}{16}\right) \setminus \left\{-\frac{61}{64}\right\}.$$

*Nhận xét:* Rất tiếc không có bạn đọc nào phát hiện được sai lầm của bài này.

---

### Đề mới: Có bao nhiêu tiếp tuyến?

*Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/photos/sai-lam-icon.webp' | relative_url }}" alt="Minh họa chuyên mục Sai lầm ở đâu?">
</figure>

**Đề bài.** *Có bao nhiêu tiếp tuyến với đồ thị $(C) : y = x^4 - 2x^2 - 1$ kẻ từ điểm $M\!\left(\dfrac{7}{3};\; -2\right)$?*

A. $1$. &emsp; B. $2$. &emsp; C. $3$. &emsp; D. $4$.

**Lời giải của bạn Duyên lớp 11A3:**

Gọi $M_0(x_0;\; x_0^4 - 2x_0^2 - 1) \in (C)$. Ta có $y' = 4x^3 - 4x$, $y'(x_0) = 4x_0^3 - 4x_0$. Tiếp tuyến với $(C)$ tại $M_0$ có phương trình:
$$y = (4x_0^3 - 4x_0)(x - x_0) + x_0^4 - 2x_0^2 - 1 \quad (d).$$
Tiếp tuyến $(d)$ đi qua điểm $M\!\left(\dfrac{7}{3};\; -2\right)$ khi và chỉ khi:
$$-2 = (4x_0^3 - 4x_0)\left(\frac{7}{3} - x_0\right) + x_0^4 - 2x_0^2 - 1$$
$$\Leftrightarrow 9x_0^4 - 28x_0^3 - 6x_0^2 + 28x_0 - 3 = 0 \Leftrightarrow (x_0^2 - 1)(x_0 - 3)(9x_0 - 1) = 0 \Leftrightarrow x_0 = \pm 1,\; x_0 = 3,\; x_0 = \frac{1}{9}.$$
Ta tìm ra $4$ giá trị của $x_0$ nên có $4$ tiếp điểm $M_0$ thỏa mãn yêu cầu bài toán. Vậy từ $M\!\left(\dfrac{7}{3};\; -2\right)$ kẻ được $4$ tiếp tuyến tới đồ thị $(C)$. Chọn đáp án **D**.

*Các bạn có tìm ra kết quả giống kết quả của bạn Duyên không?*
