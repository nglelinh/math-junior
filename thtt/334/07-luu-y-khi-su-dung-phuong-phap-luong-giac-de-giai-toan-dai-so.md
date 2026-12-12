---
layout: thtt_article
title: "Lưu ý khi sử dụng phương pháp lượng giác để giải toán đại số"
slug: "07-luu-y-khi-su-dung-phuong-phap-luong-giac-de-giai-toan-dai-so"
section: "Phương pháp giải toán"
author: "Lê Quốc Hán"
issue: 334
month: "04"
year: 2005
magazine_pages: "9–11"
pages: "9–11"
lang: vi
permalink: /thtt/334/07-luu-y-khi-su-dung-phuong-phap-luong-giac-de-giai-toan-dai-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/334/photos/banner-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

*Lê Quốc Hán (GV khoa Toán, ĐH Vinh)*

Cách đây 25 năm, báo TH&TT có đăng bài *"Phương pháp lượng giác trong đại số"* với các thí dụ đơn giản. Trong bài này, tôi muốn lưu ý các bạn một số điều khi sử dụng phương pháp lượng giác (LG), đặc biệt nêu ra những thí dụ mà nếu giải trực tiếp bằng công cụ đại số (ĐS) sẽ gặp nhiều khó khăn, thậm chí rất khó thực hiện.

### Cơ sở của phương pháp lượng giác để giải toán đại số

#### 1) Dựa vào công thức lượng giác

Từ $\cos^2\alpha + \sin^2\alpha = 1$, suy ra: nếu $a^2 + b^2 = 1$ thì tồn tại $\alpha \in [0, 2\pi)$ sao cho $\cos\alpha = a, \sin\alpha = b$.

**Thí dụ 1.** *Giải và biện luận hệ phương trình $x^2 + a^2 = y^2 + b^2 = (x-b)^2 + (y-a)^2$, trong đó $a, b$ là các tham số.*

*Lời giải.* Nếu $a = b = 0$ thì hệ có nghiệm duy nhất $x = y = 0$.

Xét $a^2 + b^2 \ne 0$. Đặt $x^2 + a^2 = y^2 + b^2 = (x-b)^2 + (y-a)^2 = R^2$ ($R > 0$). Khi đó tồn tại $\alpha, \beta \in [0, 2\pi)$ sao cho:

$$x = R\cos\alpha,\quad a = R\sin\alpha; \qquad y = R\cos\beta,\quad b = R\sin\beta.$$

Thay vào $(x-b)^2 + (y-a)^2 = R^2$ và rút gọn (chú ý $R \ne 0$), ta có $\sin(\alpha + \beta) = \frac{1}{2} = \sin\frac{\pi}{6}$, suy ra $\alpha + \beta = \frac{\pi}{6} + k2\pi$ hoặc $\alpha + \beta = \frac{5\pi}{6} + k2\pi$ ($k \in \mathbb{Z}$).

- Với $\alpha + \beta = \frac{\pi}{6} + 2k\pi$:
$$x = R\cos\left(\frac{\pi}{6} - \beta\right) = \frac{\sqrt{3}}{2}y + \frac{1}{2}b, \qquad a = R\sin\left(\frac{\pi}{6} - \beta\right) = \frac{1}{2}y - \frac{\sqrt{3}}{2}b \implies y = 2a + \sqrt{3}b,\ x = \sqrt{3}a + 2b.$$
- Trường hợp $\alpha + \beta = \frac{5\pi}{6} + 2k\pi$ giải hoàn toàn tương tự.

#### 2) Dựa vào phương trình lượng giác cơ bản

- Nếu $|a| \le 1$, tồn tại duy nhất $\alpha \in [0, \pi]$ sao cho $\cos\alpha = a$ (và $\beta \in [-\frac{\pi}{2}, \frac{\pi}{2}]$ sao cho $\sin\beta = a$).
- Với mọi $a \in \mathbb{R}$, tồn tại duy nhất $\alpha \in (-\frac{\pi}{2}, \frac{\pi}{2})$ sao cho $\operatorname{tg}\alpha = a$.

Thường dùng hai mệnh đề sau:
- **Mệnh đề 1:** $\operatorname{tg}\alpha + \operatorname{tg}\beta + \operatorname{tg}\gamma = \operatorname{tg}\alpha\operatorname{tg}\beta\operatorname{tg}\gamma \Leftrightarrow \alpha + \beta + \gamma = k\pi\ (k \in \mathbb{Z})$.
- **Mệnh đề 2:** $\operatorname{tg}\alpha\operatorname{tg}\beta + \operatorname{tg}\beta\operatorname{tg}\gamma + \operatorname{tg}\gamma\operatorname{tg}\alpha = 1 \Leftrightarrow \alpha + \beta + \gamma = \frac{\pi}{2} + k\pi\ (k \in \mathbb{Z})$.

**Thí dụ 2.** *Cho ba số $x, y, z \in (0, 1)$ thỏa mãn $xy + xz + yz = 1$. Chứng minh:*

$$\frac{x}{1-x^2} + \frac{y}{1-y^2} + \frac{z}{1-z^2} \ge \frac{3\sqrt{3}}{2}.$$

*Lời giải.* Vì $x, y, z \in (0, 1)$ nên chọn được duy nhất $\alpha, \beta, \gamma \in \left(0, \frac{\pi}{4}\right)$ sao cho $\operatorname{tg}\alpha = x, \operatorname{tg}\beta = y, \operatorname{tg}\gamma = z$. Từ $xy+yz+zx = 1$ theo MĐ2 có $\alpha + \beta + \gamma = \frac{\pi}{2} + k\pi$, suy ra $2\alpha + 2\beta + 2\gamma = \pi + 2k\pi$. Theo MĐ1:

$$\operatorname{tg}2\alpha + \operatorname{tg}2\beta + \operatorname{tg}2\gamma = \operatorname{tg}2\alpha\operatorname{tg}2\beta\operatorname{tg}2\gamma \qquad (1).$$

Vì $2\alpha, 2\beta, 2\gamma \in \left(0, \frac{\pi}{2}\right)$ nên $\operatorname{tg}2\alpha, \operatorname{tg}2\beta, \operatorname{tg}2\gamma > 0$. Đặt $m = \operatorname{tg}2\alpha + \operatorname{tg}2\beta + \operatorname{tg}2\gamma > 0$, theo BĐT Cô-si: $m \ge 3\sqrt[3]{m} \Rightarrow m^2 \ge 27 \Rightarrow m \ge 3\sqrt{3}$. Do $\operatorname{tg}2\alpha = \frac{2x}{1-x^2}$, chia hai vế cho $2$ ta có điều phải chứng minh.

*Lưu ý:* Cần chú ý cận trên và cận dưới của góc lượng giác (ở đây $x, y, z \in (0, 1)$ đảm bảo $2\alpha, 2\beta, 2\gamma \in (0, \frac{\pi}{2})$).

**Thí dụ 3.** *Giải phương trình $x^3 + \sqrt{(1-x^2)^3} = x\sqrt{2(1-x^2)}$.*

*Lời giải.* Điều kiện $|x| \le 1$. Đặt $x = \cos\alpha$ với $0 \le \alpha \le \pi$ thì $\sin\alpha \ge 0$, nên $\sqrt{1-x^2} = \sin\alpha$. Phương trình trở thành:

$$\cos^3\alpha + \sin^3\alpha = \sqrt{2}\cos\alpha\sin\alpha \qquad (3).$$

Đặt $t = \cos\alpha + \sin\alpha = \sqrt{2}\cos\left(\alpha - \frac{\pi}{4}\right)$. Vì $0 \le \alpha \le \pi$ nên $t \in [-1, \sqrt{2}]$ (4). PT (3) trở thành:

$$\frac{3t - t^3}{2} = \sqrt{2}\cdot\frac{t^2 - 1}{2} \Leftrightarrow t^3 + \sqrt{2}t^2 - 3t - \sqrt{2} = 0.$$

Giải ra $t_1 = \sqrt{2}$, $t_2 = 1 - \sqrt{2}$, $t_3 = 1 + \sqrt{2}$ (loại do (4)).
- Với $t_1 = \sqrt{2}$: $x_1 = \cos\alpha = \sin\alpha = \frac{\sqrt{2}}{2}$.
- Với $t_2 = 1 - \sqrt{2}$: $\cos\alpha + \sin\alpha = 1 - \sqrt{2}$ và $\cos\alpha\sin\alpha = 1 - \sqrt{2} < 0$, mà $\sin\alpha \ge 0$ nên $\cos\alpha < 0$, ứng với nghiệm âm của $X^2 - (1-\sqrt{2})X + 1 - \sqrt{2} = 0$, tức $x_2 = \frac{1 - \sqrt{2} - \sqrt{2\sqrt{2} - 1}}{2}$.

### Bài tập tự luyện

1. Giả sử $a^2 + b^2 = 1, c^2 + d^2 = 1, ac + bd = 0$. Chứng minh $a^2 + c^2 = 1, b^2 + d^2 = 1, ab + cd = 0$.
2. Giả sử $x^2 + y^2 \ne 0$. Chứng minh $-\sqrt{a^2+b^2} \le \frac{2axy + b(x^2-y^2)}{x^2+y^2} \le \sqrt{a^2+b^2}$.
3. Chứng minh rằng với $\forall a \in \mathbb{R}, \forall n \in \mathbb{Z}, n \ge 2$ ta có $-(1+a^2)^n \le (2a)^n + (1-a^2)^n \le (1+a^2)^n$ *(bản in gốc ghi $(2-a)^n$, về mặt lượng giác chuẩn là $(2a)^n$)*.
4. Trong tất cả các nghiệm của hệ $x^2+y^2 = 16$, $z^2+t^2 = 9$, $xt+yz \ge 12$, tìm nghiệm $(x, y, z, t)$ sao cho $x + z$ đạt giá trị lớn nhất.
5. Giải phương trình $\frac{1}{x} + \frac{1}{\sqrt{1-x^2}} = 2\left(1 + \frac{1}{\sqrt{3}}\right)$.
