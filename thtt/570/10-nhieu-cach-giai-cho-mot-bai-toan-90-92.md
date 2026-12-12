---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Giải bài toán 90 – Đề bài toán 92)"
slug: "nhieu-cach-giai-cho-mot-bai-toan-90-92"
section: "Nhiều cách giải cho một bài toán"
author: "Đoàn Như Triệu – Lê Mai – Nguyễn Đức Tấn"
issue: 570
month: 12
year: 2024
magazine_pages: "44"
pages: "44"
lang: vi
permalink: /thtt/570/nhieu-cach-giai-cho-mot-bai-toan-90-92/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

### Bài toán 90
*Rút gọn biểu thức $A = \sin 3x \cdot \cos^3 x + \cos 3x \cdot \sin^3 x$.*

**Cách 1. Khai triển $\sin 3x,\ \cos 3x$:**
$$A = (3\sin x - 4\sin^3 x)\cos^3 x + (4\cos^3 x - 3\cos x)\sin^3 x$$
$$= 3\sin x \cos^3 x - 4\sin^3 x \cos^3 x + 4\cos^3 x \sin^3 x - 3\cos x \sin^3 x$$
$$= 3\sin x \cos x (\cos^2 x - \sin^2 x) = \frac{3}{2}\sin 2x \cos 2x = \frac{3}{4}\sin 4x.$$

**Cách 2. Hạ bậc $\cos^3 x,\ \sin^3 x$:**
$$A = \sin 3x \cdot \frac{1}{4}(\cos 3x + 3\cos x) + \cos 3x \cdot \frac{1}{4}(3\sin x - \sin 3x) = \frac{3}{4}(\sin 3x \cos x + \sin x \cos 3x) = \frac{3}{4}\sin 4x.$$

**Cách 3. Hạ bậc $\sin^2 x,\ \cos^2 x$:**
$$A = \sin 3x \cos x \cos^2 x + \cos 3x \sin x \sin^2 x = \sin 3x \cos x \cdot \frac{1 + \cos 2x}{2} + \cos 3x \sin x \cdot \frac{1 - \cos 2x}{2}$$
$$= \frac{1}{2}(\sin 3x \cos x + \cos 3x \sin x) + \frac{1}{2}(\sin 3x \cos x - \cos 3x \sin x)\cos 2x$$
$$= \frac{1}{2}\sin 4x + \frac{1}{2}\sin 2x \cos 2x = \frac{1}{2}\sin 4x + \frac{1}{4}\sin 4x = \frac{3}{4}\sin 4x.$$

**Cách 4. Dùng nguyên hàm:**
Đặt $F(x) = \sin 3x \cos^3 x + \cos 3x \sin^3 x$, ta có:
$$f(x) = F'(x) = 3\cos 3x \cos^3 x - 3\sin 3x \cos^2 x \sin x - 3\sin 3x \sin^3 x + 3\cos 3x \sin^2 x \cos x$$
$$= 3(\cos 3x \cos x - \sin 3x \sin x) = 3\cos 4x.$$
Suy ra $F(x) = \int 3\cos 4x\,dx = \dfrac{3}{4}\sin 4x + c$. Thay $x = 0$ thấy $c = 0$. Tóm lại $F(x) = \dfrac{3}{4}\sin 4x$.

**Cách 5. Dùng số phức:**
Đặt $z = \cos x + i\sin x$ và $\bar{z} = \cos x - i\sin x$ (môđun bằng $1$). Theo công thức Moivre, $\cos nx = \dfrac{z^{2n} + 1}{2z^n}$ và $\sin nx = \dfrac{z^{2n} - 1}{2iz^n}$. Biểu diễn theo $z$ ta được:
$$A = \frac{z^6 - 1}{2iz^3}\left(\frac{z^2 + 1}{2z}\right)^3 + \frac{z^6 + 1}{2z^3}\left(\frac{z^2 - 1}{2iz}\right)^3 = \frac{3}{4} \cdot \frac{z^8 - 1}{2iz^4} = \frac{3}{4}\sin 4x.$$

*— Đoàn Như Triệu (TP. Hải Dương); Lê Mai (Hà Nội) biên tập*

---

### Bài toán 92 (Đề nghị)
*Mời các bạn gửi lời giải Bài toán 92 về Tòa soạn Tạp chí TH&TT trước ngày 31/1/2025.*

**Bài toán 92.** Không dùng bảng số và máy tính cầm tay, hãy tính $\tan 15^\circ$.

*— Nguyễn Đức Tấn (TP. Hồ Chí Minh)*
