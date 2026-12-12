---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp «Đã đúng chưa?» & Lời giải ngắn gọn!"
slug: 13-sai-lam-o-dau-loi-giai-ngan-gon
section: "Sai lầm ở đâu?"
author: "KIHIVI · Nguyễn Văn Xá"
issue: 476
month: "02"
year: 2017
magazine_pages: "39"
pages: "39"
lang: vi
permalink: /thtt/476/13-sai-lam-o-dau-loi-giai-ngan-gon/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/476/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

## Giải đáp: Đã đúng chưa?

*(Đề đăng trên TH&TT số 472, tháng 10 năm 2016 — KIHIVI)*

**Phân tích.** Bạn Thành đã sai khi nhận giá trị $P = -\dfrac{7}{5}$, bởi khi đó:

$$-\frac{7}{5} = P = |\sin x| + \cos x \ge \sin x + \cos x = \frac{1}{5} \quad \text{(vô lí)}.$$

**Lời giải đúng.**

*Cách 1 (sửa trực tiếp lời giải).*
- Nếu $\sin x \ge 0$ thì $P = |\sin x| + \cos x = \sin x + \cos x = \dfrac{1}{5}$.
- Nếu $\sin x < 0$ thì $P = |\sin x| + \cos x = -\sin x + \cos x$. Từ hệ
$$\begin{cases} \sin x + \cos x = \dfrac{1}{5} \\ -\sin x + \cos x = P \end{cases} \Leftrightarrow \begin{cases} \sin x = \dfrac{1}{2}\left(\dfrac{1}{5} - P\right) \\ \cos x = \dfrac{1}{2}\left(\dfrac{1}{5} + P\right) \end{cases}$$
thay vào $\sin^2 x + \cos^2 x = 1$:

$$\frac{1}{4}\left(\frac{1}{5} - P\right)^2 + \frac{1}{4}\left(\frac{1}{5} + P\right)^2 = 1 \Leftrightarrow \frac{2}{25} + 2P^2 = 4 \Leftrightarrow P^2 = \frac{49}{25} \Leftrightarrow P = \pm\frac{7}{5}.$$

Vì $\sin x < 0$ nên $P = -\sin x + \cos x > \sin x + \cos x = \frac{1}{5}$, chọn $P = \dfrac{7}{5}$. Vậy $P = \dfrac{1}{5}$ hoặc $P = \dfrac{7}{5}$.

*Cách 2.* Từ hệ $\begin{cases} \sin x + \cos x = \frac{1}{5} \\ \sin^2 x + \cos^2 x = 1 \end{cases}$ rút ra $\sin x \cdot \cos x = -\dfrac{12}{25}$. Suy ra $\sin x, \cos x$ là hai nghiệm của phương trình:

$$t^2 - \frac{1}{5}t - \frac{12}{25} = 0 \Leftrightarrow t = \frac{4}{5} \;\text{ hoặc }\; t = -\frac{3}{5}.$$

- Với $\sin x = \dfrac{4}{5},\; \cos x = -\dfrac{3}{5}$: $P = |\sin x| + \cos x = \dfrac{4}{5} - \dfrac{3}{5} = \dfrac{1}{5}$.
- Với $\sin x = -\dfrac{3}{5},\; \cos x = \dfrac{4}{5}$: $P = |\sin x| + \cos x = \dfrac{3}{5} + \dfrac{4}{5} = \dfrac{7}{5}$.

Vậy $P = \dfrac{1}{5}$ hoặc $P = \dfrac{7}{5}$.

*Nhận xét:* Tòa soạn ghi nhận các bạn học sinh gửi lời phân tích và giải đúng từ Hà Nội, Hưng Yên, Hà Nam, Thanh Hóa, Nghệ An, Thừa Thiên Huế, Tiền Giang và Bến Tre.

## Lời giải ngắn gọn!

*Nguyễn Văn Xá (GV THPT Yên Phong Số 2, Bắc Ninh)*

**Đề bài.** Trong không gian $Oxyz$, cho điểm $M(1; 0; 5)$ và hai đường thẳng $d_1, d_2$ lần lượt có phương trình tham số:

$$d_1:\; \begin{cases} x = 1 + 2t \\ y = 3 - 2t \\ z = 1 + t \end{cases} \quad (t \in \mathbb{R}) \qquad \text{và} \qquad d_2:\; \begin{cases} x = 1 - t \\ y = 2 + t \\ z = 1 - 3t \end{cases} \quad (t \in \mathbb{R}).$$

Viết phương trình đường thẳng $\Delta$ đi qua $M$ và cắt cả hai đường thẳng $d_1, d_2$.

**Lời giải của một học sinh.** Gọi $A(1 + 2t;\, 3 - 2t;\, 1 + t) = \Delta \cap d_1$ và $B(1 - t;\, 2 + t;\, 1 - 3t) = \Delta \cap d_2$. Khi đó $\overrightarrow{AB} = (-3t;\, -1 + 3t;\, -4t)$ ($\overrightarrow{AB} \neq \vec{0}\;\forall t \in \mathbb{R}$) là một vectơ chỉ phương của $\Delta$. Vậy $\Delta$ có phương trình tham số:

$$\begin{cases} x = 1 - 3t \\ y = -1 + 3t \\ z = 5 - 4t \end{cases} \quad (t \in \mathbb{R}).$$

Bạn có nhận xét gì về lời giải ngắn gọn trên?
