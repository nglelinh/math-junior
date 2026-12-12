---
layout: thtt_article
title: "Giải đáp «Lời giải \"hoàn hảo\"!» (Số 468) & Đã đúng chưa!"
slug: 15-sai-lam-o-dau-da-dung-chua
section: "Sai lầm ở đâu?"
author: "Kihivi, Nguyễn Anh Vũ"
issue: 472
month: "10"
year: 2016
magazine_pages: "39"
pages: [41]
lang: vi
permalink: /thtt/472/15-sai-lam-o-dau-da-dung-chua/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## GIẢI ĐÁP: LỜI GIẢI "HOÀN HẢO"!
*(Đề đăng trên TH&amp;TT số 468, tháng 6 năm 2016)*

**Phân tích.** Sai lầm của *Nghĩa* là từ $u^2 \ge u$ và $u \ge 0$ suy ra $u \ge 1$. Do đó miền giá trị của $u$ sai, kéo theo miền giá trị tương ứng của $f(u)$ sai.

**Lời giải đúng.** Biến đổi hệ phương trình:

$$\begin{cases} 2x - 3y - 8xy = -1 \\ 4x^2 + y^2 - 2xy + 4x - y = m \end{cases} \Leftrightarrow \begin{cases} (2x + 1) + y = 4(2x + 1)y & (1) \\ (2x + 1 + y)^2 - 3(2x + 1)y = m + 1 & (2) \end{cases}$$

Đặt $u = (2x + 1) + y \ge 0$ (vì $-\dfrac{1}{2} \le x \le 0 \le y \le 1$) thì từ $(1)$ suy ra $(2x + 1)y = \dfrac{u}{4}$. Vì $\left((2x + 1) + y\right)^2 \ge 4(2x + 1)y$ nên $u^2 \ge u$, dẫn tới $u \in \{0\} \cup [1; +\infty)$. Mặt khác, do $-\dfrac{1}{2} \le x \le 0 \le y \le 1$ nên $(1 - y)x \le 0 \Leftrightarrow 1 + y(2x + 1) \ge y + (2x + 1)$ hay $1 + \dfrac{u}{4} \ge u \Leftrightarrow u \le \dfrac{4}{3}$. Chứng tỏ $u \in \{0\} \cup \left[1; \dfrac{4}{3}\right]$.

PT $(2)$ trở thành $u^2 - \dfrac{3}{4}u = m + 1$ $(3)$. Bài toán trở thành: Tìm $m$ để PT $(3)$ có nghiệm $u \in \{0\} \cup \left[1; \dfrac{4}{3}\right]$.

Xét hàm số $f(u) = u^2 - \dfrac{3}{4}u$ với $u \in \{0\} \cup \left[1; \dfrac{4}{3}\right]$. Ta thấy $f'(u) = 2u - \dfrac{3}{4} > 0, \forall u \in \left[1; \dfrac{4}{3}\right]$ và có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/figures/sai-lam-bbt.svg' | relative_url }}" alt="Bảng biến thiên của hàm số f(u) trên đoạn [1; 4/3]">
  <figcaption>Bảng biến thiên của $f(u)$ trên $\left[1; \dfrac{4}{3}\right]$</figcaption>
</figure>

Mặt khác $f(0) = 0$. Như vậy, với $u \in \{0\} \cup \left[1; \dfrac{4}{3}\right]$ thì tập giá trị của $f(u)$ là $\{0\} \cup \left[\dfrac{1}{4}; \dfrac{7}{9}\right]$. Phương trình $(3)$ có nghiệm trên $u \in \{0\} \cup \left[1; \dfrac{4}{3}\right]$ khi:

$$\left[ \begin{aligned} \frac{1}{4} \le m + 1 &\le \frac{7}{9} \\ m + 1 &= 0 \end{aligned} \right. \Leftrightarrow \left[ \begin{aligned} -\frac{3}{4} \le m &\le -\frac{2}{9} \\ m &= -1 \end{aligned} \right.$$

Vậy với $m \in \{-1\} \cup \left[-\dfrac{3}{4}; -\dfrac{2}{9}\right]$ thì hệ đã cho có nghiệm thỏa mãn $-\dfrac{1}{2} \le x \le 0 \le y \le 1$.

*Nhận xét.* Chỉ có hai bạn tìm đúng sai lầm và đưa ra lời giải đúng: Chu Minh Huy (11 Toán 1, THPT chuyên Hưng Yên) và Hà Gia Bảo (10A1, THPT Cửa Lò, TX. Cửa Lò, Nghệ An).

*— KIHIVI*

---

## ĐÃ ĐÚNG CHƯA!

Trong tiết ôn thi THPT Quốc gia ở lớp THPT 12A4, Thầy giáo ra một bài toán sau:

*"Cho $x$ thỏa mãn $\sin x + \cos x = \dfrac{1}{5}$. Tính giá trị của biểu thức $P = |\sin x| + \cos x$."*

Bạn *Thành* xung phong lên giải. Sau đây là lời giải của bạn *Thành*:

- Nếu $\sin x \ge 0$ thì $P = |\sin x| + \cos x = \sin x + \cos x = \dfrac{1}{5}$.
- Nếu $\sin x < 0$ thì $P = |\sin x| + \cos x = -\sin x + \cos x$.

Ta có:

$$\begin{cases} \sin x + \cos x = \dfrac{1}{5} \\ -\sin x + \cos x = P \end{cases} \Leftrightarrow \begin{cases} \sin x = \dfrac{1}{2}\left(\dfrac{1}{5} - P\right) \\ \cos x = \dfrac{1}{2}\left(\dfrac{1}{5} + P\right) \end{cases}$$

$$\sin^2 x + \cos^2 x = 1 \Leftrightarrow \frac{1}{4}\left(\frac{1}{5} - P\right)^2 + \frac{1}{4}\left(\frac{1}{5} + P\right)^2 = 1$$

$$\Leftrightarrow \frac{2}{25} + 2P^2 = 4 \Leftrightarrow P^2 = \frac{49}{25} \Leftrightarrow P = \pm\frac{7}{5}.$$

Vậy $P = \dfrac{1}{5}$ hoặc $P = \dfrac{7}{5}$ hoặc $P = -\dfrac{7}{5}$.

Sau khi giải xong cả lớp trầm trồ "hay". Thầy giáo hỏi lời giải trên đúng chưa? Cả lớp im lặng, nhìn nhau với ánh mắt ngờ vực. Các bạn hãy giúp các bạn 12A4 trả lời câu hỏi trên nhé!

*— NGUYỄN ANH VŨ (GV THPT Nguyễn Bỉnh Khiêm, Hoài Ân, Bình Định)*
