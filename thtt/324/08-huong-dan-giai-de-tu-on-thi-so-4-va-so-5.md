---
layout: thtt_article
title: "Hướng dẫn giải đề tự ôn thi số 4 và số 5"
slug: "08-huong-dan-giai-de-tu-on-thi-so-4-va-so-5"
section: "Chuẩn bị thi vào Đại học"
author: "Nguyễn Thanh Cảnh, Phạm Hùng"
issue: 324
month: "06"
year: 2004
magazine_pages: "10–12"
pages: "10–12"
lang: vi
permalink: /thtt/324/08-huong-dan-giai-de-tu-on-thi-so-4-va-so-5/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/324/photos/banner-chuan-bi-thi-dh.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị thi vào Đại học">
</figure>

## Hướng dẫn giải đề tự ôn thi số 4

*(Đề đã đăng trên THTT số 322, tháng 4 năm 2004)*

**Câu I.**

1) Bạn đọc tự giải.

2) Ta có $y' = \dfrac{x^2 - 2mx + 8 - m^2}{(x - m)^2}$. Hàm số có cực đại, cực tiểu khi $y'(x) = 0$ có $2$ nghiệm phân biệt $\Leftrightarrow m < -2$ hoặc $m > 2$.

Giả sử $(x, y)$ là tọa độ điểm cực trị thì:

$$\begin{cases} y = \dfrac{x^2 + mx - 8}{x - m} \\ x^2 - 2mx + 8 - m^2 = 0 \end{cases} \Rightarrow y = \frac{x^2 + mx - 8 + (x^2 - 2mx + 8 - m^2)}{x - m} \Rightarrow y = 2x + m \quad (\text{với } m < -2 \text{ hoặc } m > 2).$$

Đây là phương trình đường thẳng qua hai điểm cực trị của đồ thị hàm số.

3) Phương trình $y = 0$ luôn có $2$ nghiệm phân biệt nên đồ thị hàm số luôn cắt trục hoành tại hai điểm phân biệt. Gọi $(x, y)$ là tọa độ giao điểm đó thì hệ số góc $k$ của tiếp tuyến tại giao điểm là:

$$k = \frac{x^2 - 2mx + 8 - m^2}{(x - m)^2} = \frac{x^2 - 2mx + 8 - m^2 + (x^2 + mx - 8)}{(x - m)^2} = \frac{2x + m}{x - m}.$$

**Câu II.**

1) Đặt $t = 2^x - 2^{-x}$, vì $x \in [0, 1]$ nên $t \in \left[0, \dfrac{3}{2}\right]$. Phương trình đã cho trở thành:

$$2t^2 - 2(m + 1)t + 4 - m = 0 \qquad (1)$$

Đặt $f(t) = 2t^2 - 2(m + 1)t + 4 - m$.

- *Trường hợp 1.* PT $(1)$ có một nghiệm thuộc $[0, 3/2]$. Điều kiện cần và đủ là $f(0) \cdot f(3/2) \le 0 \Leftrightarrow (4 - m)\left(\dfrac{11 - 8m}{2}\right) \le 0 \Leftrightarrow \dfrac{11}{8} \le m \le 4$.
- *Trường hợp 2.* PT $(1)$ có hai nghiệm thuộc $[0, 3/2]$. Điều kiện là:

$$\begin{cases} \Delta' \ge 0 \\ 2 \cdot f(0) \ge 0 \\ 2 \cdot f(3/2) \ge 0 \\ 0 \le S/2 \le 3/2 \end{cases} \Leftrightarrow \begin{cases} m^2 + 4m - 7 \ge 0 \\ 4 - m \ge 0 \\ 11 - 8m \ge 0 \\ 0 \le m + 1 \le 3 \end{cases} \Leftrightarrow -2 + \sqrt{11} \le m \le \frac{11}{8}.$$

Đáp số: $-2 + \sqrt{11} \le m \le 4$.

2) Điều kiện $-1 \le x \le 3$. Đặt $t = \sqrt{x + 1} + \sqrt{3 - x}$. PT đã cho trở thành:

$$\frac{2}{t} = 1 + \frac{t^2 - 4}{2} \Leftrightarrow (t - 2)(t^2 + 2t + 2) = 0 \Rightarrow t = 2 \Rightarrow \sqrt{3 + 2x - x^2} = 0 \Rightarrow x_1 = -1; \; x_2 = 3.$$

Thử lại đúng.

**Câu III.**

1) Ta có:

$$I = \int_0^x \sin 2t \sqrt{1 + \cos^2 t}\,dt = \int_0^x \frac{\sin 2t(1 + \cos^2 t)}{\sqrt{1 + \cos^2 t}}\,dt.$$

Đặt $u = \sqrt{1 + \cos^2 t}$ thì $du = \dfrac{-\sin 2t\,dt}{2\sqrt{1 + \cos^2 t}} \Rightarrow I = \displaystyle\int_{\sqrt{1+\cos^2 x}}^{\sqrt{2}} 2u^2\,du = \frac{2\left(2\sqrt{2} - (1 + \cos^2 x)\sqrt{1 + \cos^2 x}\right)}{3}$.

Thay vào PT đã cho nhận được $\cos^2 x = 1$, hay $\sin x = 0 \Leftrightarrow x = k\pi$ ($k \in \mathbb{Z}$).

2) Ta có $2\sin A \sin B (1 - \cos C) = 1 \Leftrightarrow [\cos(A - B) - \cos(A + B)](1 - \cos C) = 1 \Leftrightarrow (1 - \cos C)\cos(A - B) + \cos C - \cos^2 C = 1 \Leftrightarrow (1 - \cos C)[1 - \cos(A - B)] + \cos^2 C = 0 \Rightarrow \cos C = 0$ và $\cos(A - B) = 1 \Rightarrow \widehat{C} = 90^\circ, \; \widehat{A} = \widehat{B} = 45^\circ$.

**Câu IV.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/324/figures/de4-hinh-1-parabol-duong-tron.svg' | relative_url }}" alt="Hình 1 — Parabol (P) và đường tròn (C)">
  <figcaption>Hình 1</figcaption>
</figure>

1) Tọa độ giao điểm của parabol $(P)$ với đường tròn $(C)$ là nghiệm của hệ

$$\begin{cases} y^2 = 2x \\ x^2 + y^2 = 8 \end{cases} \Leftrightarrow \begin{cases} x = 2 \\ y = \pm 2 \end{cases}$$

Diện tích tam giác cong $OBC$ tính theo công thức

$$S_{OBC} = \int_0^2 \left(\sqrt{8 - x^2} - \sqrt{2x}\right) dx = \pi - \frac{2}{3}$$

(đặt $x = 2\sqrt{2}\sin t$ để tính nguyên hàm của $\sqrt{8 - x^2}$). Diện tích hình tròn là $8\pi$. Diện tích phần hình tròn nằm ngoài $(P)$ là: $4\pi + 2\left(\pi - \dfrac{2}{3}\right) = 6\pi - \dfrac{4}{3}$. Từ đó tỉ số hai phần hình tròn bị cắt bởi $(P)$ là $k = \dfrac{2\pi + 4/3}{6\pi - 4/3}$.

3) Ta có $(1 + x)^{2n+1} = \displaystyle\sum_{k=0}^{2n+1} C_{2n+1}^k x^k \Rightarrow \int_{-1}^{1} (1 + x)^{2n+1}\,dx = \int_{-1}^{1} \sum_{k=0}^{2n+1} C_{2n+1}^k x^k\,dx \Leftrightarrow \frac{2^{2n+2}}{2n+2} = \left.\left(C_{2n+1}^0 x + C_{2n+1}^1 \frac{x^2}{2} + C_{2n+1}^2 \frac{x^3}{3} + \dots + C_{2n+1}^{2n+1} \frac{x^{2n+2}}{2n+2}\right)\right|_{-1}^{1}$

$$\Rightarrow C_{2n+1}^0 + \frac{1}{3} C_{2n+1}^2 + \frac{1}{5} C_{2n+1}^4 + \dots + \frac{1}{2n-1} C_{2n+1}^{2n-2} + \frac{1}{2n+1} C_{2n+1}^{2n} = \frac{2^{2n+1}}{2n+2}.$$

Lấy $n = 1001$, ta được:

$$S = C_{2003}^0 + \frac{1}{3} C_{2003}^2 + \dots + \frac{1}{2003} C_{2003}^{2002} = \frac{2^{2003}}{2004}.$$

**Câu V.**

1) a) Tọa độ điểm cố định phải thỏa mãn hệ PT

$$\begin{cases} 2(x + 2y) = 0 \\ x^2 + y^2 - 2x - 5 = 0 \end{cases}$$

$\Rightarrow$ họ đường tròn có hai điểm cố định $M_1\left(2 - \sqrt{29}; \dfrac{-2 + \sqrt{29}}{2}\right)$; $M_2\left(2 + \sqrt{29}; \dfrac{-2 - \sqrt{29}}{2}\right)$.

b) Giả sử đường thẳng $(d)$ là trục đẳng phương của 2 đường tròn bất kì trong họ đường tròn đã cho thì $(d)$ đi qua hai điểm $M_1, M_2 \Rightarrow$ PT đường thẳng $(d)$ là $x + 2y = 0$. Vì thế mọi điểm trên $(d)$ có cùng phương tích với mọi đường tròn của họ này.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/324/figures/de4-hinh-2-hinh-chop-sabcd.svg' | relative_url }}" alt="Hình 2 — Hình chóp S.ABCD và thiết diện">
  <figcaption>Hình 2</figcaption>
</figure>

2) Gọi $N$ là giao điểm của $BM$ và $AC$ (h. 2), ta thấy $N$ là trọng tâm $\triangle ABD$. Dễ thấy $NK \parallel SA$. Ta có:

$$\frac{ON}{OA} = \frac{1}{3} \Rightarrow \frac{CN}{CA} = \frac{2}{3} \Rightarrow \frac{CK}{CS} = \frac{CN}{CA} = \frac{2}{3} \Rightarrow h_K = \frac{2}{3} h_S$$

($h_K, h_S$ lần lượt là chiều cao của các hình chóp $KBCDM, SABCD$).

Vì $S_{BCDM} = \dfrac{3\sqrt{3}a^2}{8}$, suy ra $V_{KBCDM} = \dfrac{a^3}{8}$.

*Nguyễn Thanh Cảnh (GV CĐSP Hưng Yên)*

## Hướng dẫn giải đề tự ôn thi số 5

*(Đề đã đăng trên THTT số 323, tháng 5 năm 2004)*

**Câu I.**

1) Bạn đọc tự giải.

2) Ta có $y' = 1 - \dfrac{1}{(x - 1)^2}$. Từ $x_1 + x_2 = 2$ có $(x_1 - 1)^2 = (x_2 - 1)^2 \Rightarrow y'(x_1) = y'(x_2)$ suy ra đpcm.

**Câu II.**

1) ĐK $x > 0$, vế phải của PT đã cho là $\log_2\left(\dfrac{x^2 + 1}{x}\right) = \log_2\left(x + \dfrac{1}{x}\right) \ge 1$ (do $x + \dfrac{1}{x} \ge 2, \; \forall x > 0$) $(1)$. Mặt khác bằng cách lấy đạo hàm chứng minh được vế trái của PT: $3x^2 - 2x^3 \le 1$ $(2)$. Từ $(1), (2)$ suy ra PT đã cho có nghiệm là $x = 1$. Thử lại đúng.

2) Giải, biện luận PT: $\sqrt{a - x} + \sqrt{a + x} = 4$.

ĐK: $-a \le x \le a$ $(*)$. Suy ra $a \ge 0$. Bình phương hai vế ta được $2a + 2\sqrt{a^2 - x^2} = 16 \Rightarrow \sqrt{a^2 - x^2} = 8 - a$. Với $0 \le a \le 8$ thì $x^2 = 16(a - 4)$. Với $4 \le a \le 8$ PT này có nghiệm là $x = \pm 4\sqrt{a - 4}$. Thử lại ĐK $(*)$ đúng. Kết luận: Với $a \in [4; 8]$ thì PT ban đầu có hai nghiệm $x = \pm 4\sqrt{a - 4}$, với $a \notin [4; 8]$ thì PT vô nghiệm.

**Câu III.**

1) Sử dụng công thức biến đổi tích thành tổng, ta thấy PT đã cho tương đương với:

$$\begin{aligned}
2\cos 2x(\cos 4x + \cos 2x) &= \cos 6x \\
\Leftrightarrow 2\cos 4x \cos 2x + 2\cos^2 2x &= \cos 6x \\
\Leftrightarrow \cos 6x + \cos 2x + 2\cos^2 2x &= \cos 6x \\
\Leftrightarrow \cos 2x (1 + 2\cos 2x) &= 0
\end{aligned}$$

- a) $\cos 2x = 0 \Rightarrow x = \dfrac{\pi}{4} + \dfrac{k\pi}{2}$ ($k \in \mathbb{Z}$).
- b) $1 + 2\cos 2x = 0 \Rightarrow x = \pm \dfrac{\pi}{3} + m\pi$ ($m \in \mathbb{Z}$).

2) Ta có:

$$\sin A + \sin B = 2\sin\left(\frac{A + B}{2}\right)\cos\left(\frac{A - B}{2}\right) \le 2\cos\frac{C}{2} \quad (\text{đẳng thức xảy ra khi và chỉ khi } A = B).$$

Ta có $\dfrac{1}{2}(\sin A + \sin B) \le \cos\dfrac{C}{2}$ $(1)$.

Tương tự có:

$$\frac{5}{2}(\sin B + \sin C) \le 5\cos\frac{A}{2} \qquad (2)$$
$$\frac{3}{2}(\sin C + \sin A) \le 3\cos\frac{B}{2} \qquad (3)$$

Từ $(1), (2), (3)$ suy ra:

$$2\sin A + 3\sin B + 4\sin C \le 5\cos\frac{A}{2} + 3\cos\frac{B}{2} + \cos\frac{C}{2}.$$

Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều.

**Câu IV.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/324/figures/de5-elip-tiep-tuyen-mn.svg' | relative_url }}" alt="Đề 5 Câu IV — Tiếp tuyến của elip (E) cắt t1, t2 tại M, N">
</figure>

Giả sử $(t)$ tiếp xúc với $(E)$ tại điểm $T(x_0, y_0)$, PT của $(t)$ là $x_0 x + 4y_0 y = 4$. Do $M, N$ là giao điểm của $(t)$ với $t_1, t_2$ nên có $M\left(-2, \dfrac{2 + x_0}{2y_0}\right)$; $N\left(2, \dfrac{2 - x_0}{2y_0}\right)$.

1) Ta có:

$$\overline{A_1 M} \cdot \overline{A_2 N} = |y_M| \cdot |y_N| = \left|\frac{2 + x_0}{2y_0}\right| \cdot \left|\frac{2 - x_0}{2y_0}\right| = \left|\frac{4 - x_0^2}{4y_0^2}\right| = 1.$$

2) Tọa độ hai tiêu điểm của $(E)$ là $F_1(-\sqrt{3}, 0)$, $F_2(\sqrt{3}, 0)$. Khi đó $\overrightarrow{F_1 M} = \left(-2 + \sqrt{3}, \dfrac{2 + x_0}{2y_0}\right)$; $\overrightarrow{F_1 N} = \left(2 + \sqrt{3}, \dfrac{2 - x_0}{2y_0}\right) \Rightarrow \overrightarrow{F_1 M} \cdot \overrightarrow{F_1 N} = 0$ hay $\overrightarrow{F_1 M} \perp \overrightarrow{F_1 N}$. Tương tự $\overrightarrow{F_2 M} \perp \overrightarrow{F_2 N}$. Do đó đường tròn đường kính $MN$ luôn đi qua hai tiêu điểm $F_1, F_2$ của $(E)$.

**Câu V.**

1) Với $x \ne 0$ ta có:

$$\int \frac{x^2 + 1}{x^4 - 3x^2 + 1}\,dx = \int \frac{1 + \dfrac{1}{x^2}}{x^2 + \dfrac{1}{x^2} - 3}\,dx = \int \frac{d\left(x - \dfrac{1}{x}\right)}{\left(x - \dfrac{1}{x}\right)^2 - 1} = \int \frac{du}{u^2 - 1} = \frac{1}{2}\int \left(\frac{1}{u - 1} - \frac{1}{u + 1}\right) du = \frac{1}{2}\ln\left|\frac{u - 1}{u + 1}\right| + C$$

(với $u = x - \dfrac{1}{x}$).

2) Từ $(1 + x)^n = C_n^0 + C_n^1 x + \dots + C_n^n x^n$. Lấy đạo hàm hai vế và cho $x = 1$ được:

$$1 \cdot C_n^1 + 2 C_n^2 + \dots + n \cdot C_n^n = n \cdot 2^{n-1}.$$

Tiếp tục xét tiếp đạo hàm cấp hai, đồng thời cho $x = 1$ thì có:

$$2 \cdot 1 \cdot C_n^2 + 3 \cdot 2 \cdot C_n^3 + \dots + n(n - 1) C_n^n = n(n - 1) \cdot 2^{n-2}.$$

Từ đó:

$$\sum_{k=1}^n k^2 C_n^k = \sum_{k=1}^n [k(k - 1) + k] C_n^k = \sum_{k=1}^n k(k - 1) C_n^k + \sum_{k=1}^n k C_n^k = n(n - 1) \cdot 2^{n-2} + n \cdot 2^{n-1} = n(n + 1) \cdot 2^{n-2}.$$

*Phạm Hùng (GV PTCTT – ĐHKHTN Hà Nội)*
