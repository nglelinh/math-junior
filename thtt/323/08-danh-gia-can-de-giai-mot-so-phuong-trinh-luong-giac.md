---
layout: thtt_article
title: "Đánh giá cận để giải một số phương trình lượng giác"
slug: "08-danh-gia-can-de-giai-mot-so-phuong-trinh-luong-giac"
section: "Phương pháp giải toán"
author: "Hà Chí Đạt (GV CĐSP Kĩ thuật Nam Định)"
issue: 323
month: "05"
year: 2004
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/323/08-danh-gia-can-de-giai-mot-so-phuong-trinh-luong-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/323/photos/banner-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Một số phương trình (PT) lượng giác nếu sử dụng phương pháp đánh giá cận sẽ tìm được nghiệm nhanh gọn và dễ dàng hơn so với các phương pháp biến đổi thông thường khác. Ngoài ra phương pháp đánh giá cận nhiều khi rất hiệu quả nếu PT lượng giác vô nghiệm.

### I. Nội dung phương pháp đánh giá cận

Giả sử ta dùng các phép biến đổi tương đương để đưa PT lượng giác đã cho về dạng:
$$f(\sin x, \cos x) = \varphi(\sin x, \cos x) \qquad (1)$$
và tìm được các cận trên và cận dưới của hàm $f$ và $\varphi$ với mọi $x$ như sau:
$$\begin{cases} f(\sin x, \cos x) \le \alpha \\ \varphi(\sin x, \cos x) \ge \beta \end{cases} \qquad (2)$$

Có thể xảy ra một trong ba trường hợp sau đây:

1) *Nếu $\alpha = \beta$:* Khi đó việc giải PT $(1)$ tương đương với việc giải hệ:
$$\begin{cases} f(\sin x, \cos x) = \alpha \\ \varphi(\sin x, \cos x) = \alpha \end{cases} \qquad (3)$$

2) *Nếu $\alpha < \beta$:* Khi đó từ hệ $(2)$ ta có $\varphi(\sin x, \cos x) \ge \beta > \alpha \ge f(\sin x, \cos x)$. Suy ra PT $(1)$ vô nghiệm.

3) *Nếu $\alpha > \beta$:* Khi đó phương pháp đánh giá cận có thể không còn hiệu lực nữa, ta phải tìm cách giải khác.

### II. Một số bài toán minh họa

**Ví dụ 1.** *Giải phương trình*
$$\sin^2 x(1 + \sin^2 x) = \cos x(1 - \cos x).$$

*Lời giải.* Biến đổi PT đã cho về dạng:
$$1 + \sin^4 x = \cos x.$$
Xét vế trái $1 + \sin^4 x \ge 1$, vế phải $\cos x \le 1$. PT này tương đương với hệ:
$$\begin{cases} 1 + \sin^4 x = 1 \\ \cos x = 1 \end{cases} \Rightarrow \begin{cases} \sin x = 0 \\ \cos x = 1. \end{cases}$$
Nghiệm PT là $x = 2k\pi$ ($k \in \mathbb{Z}$). Thử lại đúng.

**Ví dụ 2.** *Giải phương trình $\sin^3 x + \cos^3 x = 1$.*

*Lời giải.* Biến đổi PT về dạng $\sin^3 x + \cos^3 x = \sin^2 x + \cos^2 x$. Suy ra:
$$\sin^2 x(\sin x - 1) = \cos^2 x(1 - \cos x) \qquad (1)$$
Do $\sin x \le 1$; $\cos x \le 1$, nên $\sin^2 x(\sin x - 1) \le 0$ và $\cos^2 x(1 - \cos x) \ge 0$. PT $(1)$ tương đương với hệ:
$$\begin{cases} \sin^2 x(\sin x - 1) = 0 & (2) \\ \cos^2 x(1 - \cos x) = 0 & (3) \end{cases}$$
- Nếu $\sin x = 0$ thì $\cos x \ne 0$, từ $(3)$ có $\cos x = 1 \Rightarrow x = 2k\pi$ ($k \in \mathbb{Z}$).
- Nếu $\cos x = 0$ thì $\sin x \ne 0$, từ $(2)$ có $\sin x = 1 \Rightarrow x = \dfrac{\pi}{2} + 2m\pi$ ($m \in \mathbb{Z}$).

Thử lại đúng.

**Ví dụ 3.** *Giải phương trình*
$$\sin x + \frac{1}{\sin x} = 2^{\cos x} \qquad (4)$$

*Lời giải.* Điều kiện $\sin x \ne 0$. Ta có:
$$\left|\sin x + \frac{1}{\sin x}\right| \ge 2.$$
Mặt khác $0 < 2^{\cos x} \le 2$ nên PT $(4)$ tương đương với hệ:
$$\begin{cases} \sin x + \dfrac{1}{\sin x} = 2 \\ 2^{\cos x} = 2 \end{cases} \Rightarrow \begin{cases} (\sin x - 1)^2 = 0 \\ \cos x = 1 \end{cases} \Rightarrow \begin{cases} \sin x = 1 \\ \cos x = 1. \end{cases}$$
Vậy PT $(4)$ vô nghiệm.

**Ví dụ 4.** *Giải phương trình:*
$$x^6 + \cos^5 x = 0.$$

*Lời giải.* Ta có $x^6 = -\cos^5 x$ $(5)$.
Vì $-1 \le -\cos^5 x \le 1$, nên để phương trình có nghiệm thì điều kiện cần cho $(5)$ là:
$$0 \le x^6 \le 1 \Rightarrow -1 \le x \le 1 \Rightarrow -\frac{\pi}{2} < x < \frac{\pi}{2} \Rightarrow \cos x > 0 \Rightarrow -\cos^5 x < 0,$$
nhưng $x^6 \ge 0$ nên từ $(5)$ suy ra phương trình vô nghiệm.

**Ví dụ 5.** *Giải phương trình:*
$$\operatorname{cotg} 2x + \operatorname{cotg} 3x + \frac{1}{\sin x \cdot \sin 2x \cdot \sin 3x} = 0 \qquad (6)$$

*Lời giải.* Điều kiện $\sin x \ne 0$, $\sin 2x \ne 0$, $\sin 3x \ne 0$.
Phương trình đã cho tương đương với:
$$\frac{\cos 2x \cdot \sin 3x + \cos 3x \cdot \sin 2x}{\sin 2x \cdot \sin 3x} + \frac{1}{\sin x \cdot \sin 2x \cdot \sin 3x} = 0$$
Hay $\dfrac{\sin x \cdot \sin 5x + 1}{\sin x \cdot \sin 2x \cdot \sin 3x} = 0 \Rightarrow \sin x \cdot \sin 5x = -1$ $(7)$.

Ta có $|\sin x \cdot \sin 5x| \le 1$, nên PT $(7)$ tương đương với hệ:
$$\begin{cases} \sin x = 1 \\ \sin 5x = -1 \end{cases} \quad (8) \qquad \text{hoặc} \qquad \begin{cases} \sin x = -1 \\ \sin 5x = 1 \end{cases} \quad (9)$$

Giải hệ $(8)$ ta được $x = \dfrac{\pi}{2} + 2k\pi$ và $x = \dfrac{1}{5}\left(-\dfrac{\pi}{2} + 2h\pi\right)$ với $k, h \in \mathbb{Z}$. Từ đó:
$$\frac{\pi}{2} + 2k\pi = \frac{-\pi}{10} + \frac{2h\pi}{5} \Rightarrow 2(h - 5k) = 3.$$
PT này vô nghiệm nguyên. Lập luận tương tự thì hệ $(9)$ cũng vô nghiệm. Vậy PT $(6)$ vô nghiệm.

---

Bây giờ xin bạn đọc thử sử dụng phương pháp đánh giá cận để giải các PT sau:

1) $\sin^5 x + \cos^5 x = 1$
2) $\sin 7x + \cos 2x + 2 = 0$
3) $\sin^4 x + \cos^2 2x = 2$
4) $\sin 4x \cdot \cos 16x = 1$.
