---
layout: thtt_article
title: "Giải đáp một số bài toán thi tuyển sinh đại học"
slug: "04-giai-dap-mot-so-bai-toan-thi-tuyen-sinh-dai-hoc"
section: "Trả lời bạn đọc"
author: "N.T.L"
issue: 278
month: "08"
year: 2000
magazine_pages: "5"
pages: "5"
lang: vi
permalink: /thtt/278/04-giai-dap-mot-so-bai-toan-thi-tuyen-sinh-dai-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/278/photos/banner-tra-loi-ban-doc.webp' | relative_url }}" alt="Chuyên mục Trả lời bạn đọc">
</figure>

> **LTS:** Tòa soạn nhận được nhiều thư của bạn đọc. Xin giải đáp 4 bài toán dưới đây, ngoài ra một số bài toán khác có trong bài viết của thầy giáo Trần Đức Chiến vừa gửi tới Tòa soạn. Xin đăng kịp thời bài viết này (trang 6) như là lời giải đáp cho các bạn.

## Câu II.2, ĐH Giao thông vận tải Hà Nội

*Tìm $a$ để phương trình sau có nghiệm duy nhất:*

$$1 + \sin^2 ax = \cos x \qquad (*)$$

**Đáp:** Với mọi $x$ ta có $1 + \sin^2 ax \ge 1 \ge \cos x$, nên:

$$(*) \Leftrightarrow \begin{cases} 1 + \sin^2 ax = 1 \\ \cos x = 1 \end{cases} \Leftrightarrow \begin{cases} \sin ax = 0 \\ \cos x = 1 \end{cases} \Leftrightarrow \begin{cases} ax = k\pi \\ x = 2n\pi \end{cases} \quad \text{với } k, n \in \mathbb{Z}.$$

Nếu $a = 0$ thì phương trình có vô số nghiệm $x = 2n\pi$ ($n \in \mathbb{Z}$).

Nếu $a \ne 0$ thì $(*) \Leftrightarrow \begin{cases} x = 2n\pi \\ \dfrac{k}{a} = 2n \end{cases}$.

Vì $x = 0$ luôn thỏa mãn phương trình nên $(*)$ có nghiệm duy nhất $\Leftrightarrow x \ne 0$ không thỏa mãn $(*)$. Khi đó $x \ne 0 \Leftrightarrow n \ne 0$, nên $a = \dfrac{k}{2n}$.

Nếu $a$ là số vô tỉ thì không tồn tại $k \in \mathbb{Z}; n \in \mathbb{Z}; n \ne 0$ để $x = 2n\pi$ là nghiệm $\Rightarrow (*)$ có nghiệm duy nhất.

Nếu $a$ là số hữu tỉ thì $a = \dfrac{p}{q}$ với $p, q \in \mathbb{Z}$ và $q \ne 0$. Khi đó chọn $k = 2p; n = q \ne 0$ thì $x = 2n\pi \ne 0$ là nghiệm của $(*) \Rightarrow a$ là số hữu tỉ không thỏa mãn bài toán. Tóm lại: $(*)$ có nghiệm duy nhất $\Leftrightarrow a$ là số vô tỉ.

*Chú ý:* Đây là một bài toán thi vào Đại học của Liên Xô trước đây.

## Câu II.2, ĐH Kiến trúc và Câu III.2, ĐH Thái Nguyên

*Giải phương trình:* $\log_7 x = \log_3(\sqrt{x} + 2)$.

**Đáp:** Đặt $t = \log_7 x \Leftrightarrow x = 7^t$. Khi đó phương trình trở thành:

$$t = \log_3(\sqrt{7}^t + 2) \Leftrightarrow 3^t = (\sqrt{7})^t + 2 \Leftrightarrow 1 = \left(\frac{\sqrt{7}}{3}\right)^t + 2\left(\frac{1}{3}\right)^t.$$

Ta có $f(t) = \left(\dfrac{\sqrt{7}}{3}\right)^t + 2\left(\dfrac{1}{3}\right)^t$ là hàm số nghịch biến trên $\mathbb{R}$ và $f(2) = 1$ nên $f(t) = f(2) \Leftrightarrow t = 2 \Leftrightarrow x = 49$.

## Câu II.1, ĐH Sư phạm Hà Nội

*Giải hệ:*

$$\begin{cases} y + xy^2 = 6x^2 \\ 1 + x^2y^2 = 5x^2 \end{cases}$$

**Đáp:** $x = 0$ không thỏa mãn hệ nên hệ tương đương với:

$$\begin{cases} \dfrac{y}{x^2} + \dfrac{y^2}{x} = 6 \\ \dfrac{1}{x^2} + y^2 = 5 \end{cases} \Leftrightarrow \begin{cases} \dfrac{y}{x}\left(\dfrac{1}{x} + y\right) = 6 \\ \left(\dfrac{1}{x} + y\right)^2 - 2\dfrac{y}{x} = 5 \end{cases}$$

Đặt $u = \dfrac{y}{x}$ và $v = \dfrac{1}{x} + y$ ta có:

$$\begin{cases} uv = 6 \\ v^2 - 2u = 5 \end{cases} \Leftrightarrow \begin{cases} u = \dfrac{v^2 - 5}{2} \\ v^3 - 5v - 12 = 0 \end{cases} \Leftrightarrow \begin{cases} v = 3 \\ u = 2 \end{cases}$$

Từ đó hệ có 2 nghiệm: $(1; 2)$, $\left(\dfrac{1}{2}; 1\right)$.

## Câu II.3, ĐH Ngoại thương (CSII)

*Cho các số dương $x$ và $y$ thỏa mãn điều kiện: $x^2 + y^3 \ge x^3 + y^4$. Chứng minh rằng:*

$$x^3 + y^3 \le x^2 + y^2 \le x + y \le 2.$$

**Đáp:** Từ giả thiết ta thấy không xảy ra khả năng $x > 1$ và $y > 1$.

- Nếu $0 < x, y \le 1$ thì $x^3 \le x^2 \le x \le 1$ và $y^3 \le y^2 \le y \le 1$ nên suy ra đpcm.
- Nếu $0 < x \le 1$ và $y > 1$ thì $x^2(1 - x) \le x^k(1 - x)$ và $y^3(1 - y) \le y^k(1 - y)$ với $k \le 2$. Do đó:
$$x^k(1 - x) + y^k(1 - y) \ge x^2(1 - x) + y^3(1 - y) \ge 0$$
(vì $x^2 + y^3 \ge x^3 + y^4$) với $k \le 2$. Lần lượt thay $k = 0; 1; 2$ ta có đpcm.
- Nếu $0 < y \le 1$ và $x > 1$, vẫn làm tương tự trường hợp trên.

*N.T.L*
