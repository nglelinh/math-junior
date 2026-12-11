---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Giải bài toán 90 & Đề bài toán 92"
slug: "10-nhieu-cach-giai-cho-mot-bai-toan-90"
section: "Nhiều cách giải cho một bài toán"
author: "Đoàn Như Triệu, Lê Mai & Nguyễn Đức Tấn"
issue: 570
month: 12
year: 2024
magazine_pages: "44"
lang: vi
permalink: /thtt/570/10-nhieu-cach-giai-cho-mot-bai-toan-90/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/photos/sec-nhieucachgiai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

### Giải bài toán 90

**Bài toán 90.** *Rút gọn biểu thức*
$$A = \sin 3x \cdot \cos^3 x + \cos 3x \cdot \sin^3 x.$$

**Cách 1. Khai triển $\sin 3x, \cos 3x$:**
$$\begin{aligned}
A &= (3\sin x - 4\sin^3 x)\cos^3 x + (4\cos^3 x - 3\cos x)\sin^3 x \\
&= 3\sin x \cos^3 x - 4\sin^3 x \cos^3 x + 4\cos^3 x \sin^3 x - 3\cos x \sin^3 x \\
&= 3\sin x \cos x (\cos^2 x - \sin^2 x) = \frac{3}{2}\sin 2x \cos 2x = \frac{3}{4}\sin 4x.
\end{aligned}$$

**Cách 2. Hạ bậc $\cos^3 x, \sin^3 x$:**
$$A = \sin 3x \cdot \frac{1}{4}(\cos 3x + 3\cos x) + \cos 3x \cdot \frac{1}{4}(3\sin x - \sin 3x) = \frac{3}{4}(\sin 3x \cos x + \sin x \cos 3x) = \frac{3}{4}\sin 4x.$$

**Cách 3. Hạ bậc $\sin^2 x, \cos^2 x$:**
$$\begin{aligned}
A &= \sin 3x \cos x \cos^2 x + \cos 3x \sin x \sin^2 x \\
&= \sin 3x \cos x \cdot \frac{1 + \cos 2x}{2} + \cos 3x \sin x \cdot \frac{1 - \cos 2x}{2} \\
&= \frac{1}{2}(\sin 3x \cos x + \cos 3x \sin x) + \frac{1}{2}(\sin 3x \cos x - \cos 3x \sin x)\cos 2x \\
&= \frac{1}{2}\sin 4x + \frac{1}{2}\sin 2x \cos 2x = \frac{1}{2}\sin 4x + \frac{1}{4}\sin 4x = \frac{3}{4}\sin 4x.
\end{aligned}$$

**Cách 4. Dùng nguyên hàm:**
Đặt $f(x) = F'(x) = (\sin 3x \cos^3 x + \cos 3x \sin^3 x)' = (\sin 3x \cos^3 x)' + (\cos 3x \sin^3 x)'$
$$\begin{aligned}
&= 3\cos 3x \cos^3 x + \sin 3x \cdot 3\cos^2 x (-\sin x) + (-3\sin 3x \sin^3 x + \cos 3x \cdot 3\sin^2 x \cos x) \\
&= 3\cos 3x \cos^3 x - 3\sin 3x \cos^2 x \sin x - 3\sin 3x \sin^3 x + 3\cos 3x \sin^2 x \cos x \\
&= 3(\cos 3x \cos x - \sin 3x \sin x) = 3\cos 4x.
\end{aligned}$$
Vậy $f(x) = F'(x) = 3\cos 4x$, suy ra:
$$F(x) = \int f(x)\,dx = \int 3\cos 4x \cdot \frac{1}{4}\,d(4x) = \frac{3}{4}\sin 4x + C.$$
Dễ thấy $C = 0$ (thay $x = 0$). Tóm lại $F(x) = \frac{3}{4}\sin 4x$.

**Cách 5. Dùng số phức:**
Dạng lượng giác của số phức $z = \cos x + i\sin x$ và $\bar{z} = \cos x - i\sin x$ (với môđun bằng $1$). Theo công thức Moivre:
$$z^n = \cos nx + i\sin nx;\qquad \bar{z}^n = \cos nx - i\sin nx.$$
Từ đây ta rút $\cos nx$ và $\sin nx$:
$$\cos nx = \frac{z^{2n} + 1}{2z^n};\qquad \sin nx = \frac{z^{2n} - 1}{2iz^n}.$$
Trong biểu thức $A = \sin 3x \cos^3 x + \cos 3x \sin^3 x$, biểu diễn $\sin 3x, \cos 3x, \sin x, \cos x$ theo $z$ ta được:
$$A = \frac{z^6 - 1}{2iz^3} \cdot \left(\frac{z^2 + 1}{2z}\right)^3 + \frac{z^6 + 1}{2z^3} \cdot \left(\frac{z^2 - 1}{2iz}\right)^3.$$
Sau khi rút gọn ta có:
$$A = \frac{3}{4} \cdot \frac{z^8 - 1}{2iz^4} = \frac{3}{4}\sin 4x.$$

*Đoàn Như Triệu (Số 11/2A6, Chương Dương, TP. Hải Dương)*

*(Tòa soạn ghi nhận các bạn học sinh tại THPT Lê Thánh Tông, TP. Hồ Chí Minh cũng đóng góp các cách giải tương tự.)*

*Lê Mai (Hà Nội)*

---

### Đề bài toán 92

*Mời các bạn gửi lời giải Bài toán 92 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 31/1/2025.*

**Bài toán 92.** *Không dùng bảng số và máy tính cầm tay, hãy tính $\tan 15^\circ$.*

*Nguyễn Đức Tấn (TP. Hồ Chí Minh)*
