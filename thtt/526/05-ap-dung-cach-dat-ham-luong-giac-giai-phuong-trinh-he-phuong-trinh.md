---
layout: thtt_article
title: "Áp dụng cách đặt hàm lượng giác để giải một số phương trình, hệ phương trình đại số"
slug: "05-ap-dung-cach-dat-ham-luong-giac-giai-phuong-trinh-he-phuong-trinh"
section: "Diễn đàn dạy học toán"
author: "TS. Hoàng Ngự Huấn, TS. Phạm Tuấn Cường, ThS. Lê Thị Hương Giang (Đại học Mỏ – Địa chất, Hà Nội)"
issue: 526
month: 4
year: 2021
magazine_pages: "19–22"
pages: "19–22"
lang: vi
permalink: /thtt/526/05-ap-dung-cach-dat-ham-luong-giac-giai-phuong-trinh-he-phuong-trinh/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/526/photos/sec-dien-dan.webp' | relative_url }}" alt="Diễn đàn dạy học toán">
</figure>

Trong nhiều bài toán giải phương trình và hệ phương trình đại số, việc khai thác cấu trúc biểu thức (như $\sqrt{1 - x^2}$, $\sqrt{x^2 - 1}$, $\sqrt{1 + x^2}$, $3x - 4x^3$, $4x^3 - 3x$, $\dfrac{2x}{1 - x^2}$, ...) để đặt ẩn phụ lượng giác giúp bài toán trở nên ngắn gọn, tự nhiên và tránh được các phép biến đổi bậc cao cồng kềnh. Dưới đây là 7 thí dụ điển hình minh họa cho phương pháp này.

**Thí dụ 1.** Giải phương trình:
$$x + \frac{x}{\sqrt{x^2 - 1}} = \frac{35}{12}.$$

*Cách 1 (Biến đổi đại số trực tiếp).* Điều kiện $x > 1$ (do $x \le -1$ thì vế trái âm). Bình phương hai vế và thu gọn đưa về phương trình bậc bốn theo $x$, sau đó phân tích thành nhân tử.

*Cách 2 (Đặt ẩn phụ đại số).* Đặt $t = \sqrt{x^2 - 1} > 0$, giải hệ liên hệ giữa $x$ và $t$.

*Cách 3 (Đặt ẩn phụ lượng giác).* Do $x > 1$, đặt $x = \dfrac{1}{\sin z}$ với $z \in \left(0; \dfrac{\pi}{2}\right)$. Khi đó $\sqrt{x^2 - 1} = \cot z$ và phương trình trở thành:
$$\frac{1}{\sin z} + \frac{1}{\cos z} = \frac{35}{12} \Leftrightarrow \frac{\sin z + \cos z}{\sin z \cos z} = \frac{35}{12}.$$
Đặt $t = \sin z + \cos z \in (1; \sqrt{2}]$, ta có $\sin z \cos z = \dfrac{t^2 - 1}{2}$, nên:
$$\frac{2t}{t^2 - 1} = \frac{35}{12} \Leftrightarrow 35t^2 - 24t - 35 = 0 \Leftrightarrow t = \frac{7}{5} \quad (\text{do } t > 1).$$
Suy ra $\sin z + \cos z = \dfrac{7}{5}$ và $\sin z \cos z = \dfrac{12}{25}$, dẫn tới $\sin z = \dfrac{3}{5}$ hoặc $\sin z = \dfrac{4}{5}$.
Vậy phương trình có hai nghiệm: $x_1 = \dfrac{5}{3}$ và $x_2 = \dfrac{5}{4}$.

---

**Thí dụ 2.** Giải phương trình:
$$\sqrt{1 - x^2} = 3x - 4x^3.$$

*Lời giải.* Điều kiện $|x| \le 1$. Đặt $x = \sin\varphi$ với $\varphi \in \left[-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right]$ thì $\sqrt{1 - x^2} = \cos\varphi$ và $3x - 4x^3 = \sin 3\varphi$. Phương trình trở thành:
$$\cos\varphi = \sin 3\varphi = \cos\left(\frac{\pi}{2} - 3\varphi\right) \Leftrightarrow \left[\begin{array}{l}3\varphi + \varphi = \dfrac{\pi}{2} + 2k\pi \\ \dfrac{\pi}{2} - 3\varphi = -\varphi + 2k\pi\end{array}\right. \Leftrightarrow \left[\begin{array}{l}\varphi = \dfrac{\pi}{8} + \dfrac{k\pi}{2} \\ \varphi = \dfrac{\pi}{4} + k\pi\end{array}\right. (k \in \mathbb{Z}).$$
Lọc các nghiệm thuộc $\left[-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right]$, ta thu được $\varphi \in \left\{-\dfrac{3\pi}{8}, \dfrac{\pi}{8}, \dfrac{\pi}{4}\right\}$.
Vậy phương trình có $3$ nghiệm:
$$x_1 = \sin\frac{\pi}{4} = \frac{\sqrt{2}}{2}, \quad x_2 = \sin\frac{\pi}{8} = \frac{1}{2}\sqrt{2 - \sqrt{2}}, \quad x_3 = -\sin\frac{3\pi}{8} = -\frac{1}{2}\sqrt{2 + \sqrt{2}}.$$

---

**Thí dụ 3.** Giải phương trình:
$$x^2\sqrt{1 - x^2} = |x|^3 - |x| + \frac{1}{\sqrt{2}}.$$

*Lời giải.* Điều kiện $|x| \le 1$. Đặt $|x| = \sin\varphi$ với $\varphi \in \left[0; \dfrac{\pi}{2}\right]$. Khi đó $\sqrt{1 - x^2} = \cos\varphi$, phương trình trở thành:
$$\sin^2\varphi \cos\varphi = \sin^3\varphi - \sin\varphi + \frac{1}{\sqrt{2}} = -\sin\varphi \cos^2\varphi + \frac{1}{\sqrt{2}}$$
$$\Leftrightarrow \sin\varphi \cos\varphi (\sin\varphi + \cos\varphi) = \frac{1}{\sqrt{2}}.$$
Đặt $t = \sin\varphi + \cos\varphi \in [1; \sqrt{2}]$ thì $\sin\varphi \cos\varphi = \dfrac{t^2 - 1}{2}$, suy ra:
$$t(t^2 - 1) = \sqrt{2} \Leftrightarrow t^3 - t - \sqrt{2} = 0 \Leftrightarrow (t - \sqrt{2})(t^2 + \sqrt{2}t + 1) = 0 \Leftrightarrow t = \sqrt{2}.$$
Từ $\sin\varphi + \cos\varphi = \sqrt{2}$ và $\varphi \in \left[0; \dfrac{\pi}{2}\right]$ suy ra $\varphi = \dfrac{\pi}{4} \Rightarrow |x| = \dfrac{\sqrt{2}}{2}$.
Vậy phương trình có hai nghiệm $x = \pm\dfrac{\sqrt{2}}{2}$.

---

**Thí dụ 4.** Giải phương trình:
$$2(2x^2 - 1)^2 - 1 = x.$$

*Lời giải.* Nhận xét: nếu $|x| > 1$ thì $2x^2 - 1 > 1 \Rightarrow 2(2x^2 - 1)^2 - 1 > 2(2x^2 - 1) - 1 = 4x^2 - 3$. Mà $4x^2 - 3 - x = (4x + 3)(x - 1) > 0$ khi $x > 1$ (và hiển nhiên $2(2x^2 - 1)^2 - 1 > 1 > x$ khi $x < -1$), nên phương trình vô nghiệm với $|x| > 1$.

Do đó mọi nghiệm phải thỏa mãn $|x| \le 1$. Đặt $x = \cos\alpha$ với $\alpha \in [0; \pi]$, khi đó $2x^2 - 1 = \cos 2\alpha$ và $2(2x^2 - 1)^2 - 1 = \cos 4\alpha$. Phương trình trở thành:
$$\cos 4\alpha = \cos\alpha \Leftrightarrow \left[\begin{array}{l}4\alpha = \alpha + 2k\pi \\ 4\alpha = -\alpha + 2k\pi\end{array}\right. \Leftrightarrow \left[\begin{array}{l}\alpha = \dfrac{2k\pi}{3} \\ \alpha = \dfrac{2k\pi}{5}\end{array}\right. (k \in \mathbb{Z}).$$
Lọc các giá trị $\alpha \in [0; \pi]$, ta được $\alpha \in \left\{0, \dfrac{2\pi}{3}, \dfrac{2\pi}{5}, \dfrac{4\pi}{5}\right\}$.
Vậy phương trình có $4$ nghiệm phân biệt:
$$x_1 = 1, \quad x_2 = -\frac{1}{2}, \quad x_3 = \cos\frac{2\pi}{5}, \quad x_4 = \cos\frac{4\pi}{5}.$$

---

**Thí dụ 5.** Giải phương trình:
$$\sqrt{1 + x^2} + x = \frac{1}{(1 + x^2)\sqrt{1 + x^2}}.$$

*Lời giải.* Đặt $x = \tan\alpha$ với $\alpha \in \left(-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right)$. Khi đó $\sqrt{1 + x^2} = \dfrac{1}{\cos\alpha}$, phương trình trở thành:
$$\frac{1 + \sin\alpha}{\cos\alpha} = \cos^3\alpha \Leftrightarrow 1 + \sin\alpha = \cos^4\alpha = (1 - \sin^2\alpha)^2 = (1 + \sin\alpha)^2(1 - \sin\alpha)^2.$$
Do $1 + \sin\alpha > 0$ trên $\left(-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right)$, chia hai vế cho $1 + \sin\alpha$:
$$(1 + \sin\alpha)(1 - \sin\alpha)^2 = 1 \Leftrightarrow \sin^3\alpha - \sin^2\alpha - \sin\alpha = 0 \Leftrightarrow \sin\alpha(\sin^2\alpha - \sin\alpha - 1) = 0.$$
- Trường hợp 1: $\sin\alpha = 0 \Rightarrow \alpha = 0 \Rightarrow x = 0$.
- Trường hợp 2: $\sin^2\alpha - \sin\alpha - 1 = 0 \Rightarrow \sin\alpha = \dfrac{1 - \sqrt{5}}{2}$ (do $|\sin\alpha| < 1$). Khi đó $\cos^2\alpha = 1 - \sin^2\alpha = -\sin\alpha = \dfrac{\sqrt{5} - 1}{2}$, nên $\tan^2\alpha = \dfrac{\sin^2\alpha}{\cos^2\alpha} = -\sin\alpha = \dfrac{\sqrt{5} - 1}{2}$, và vì $\sin\alpha < 0$ ta có $x = \tan\alpha = -\sqrt{\dfrac{\sqrt{5} - 1}{2}}$.

Vậy phương trình có hai nghiệm: $x_1 = 0$ và $x_2 = -\sqrt{\dfrac{\sqrt{5} - 1}{2}}$.

---

**Thí dụ 6.** Giải hệ phương trình:
$$\begin{cases} (4x^3 - 3x)^6 + (4y^3 - 3y)^6 = 1 \\ x^2 + y^2 = 1. \end{cases}$$

*Lời giải.* Từ phương trình thứ hai, đặt $x = \sin\alpha,\ y = \cos\alpha$ với $\alpha \in [0; 2\pi)$. Khi đó $4x^3 - 3x = -\sin 3\alpha$ và $4y^3 - 3y = \cos 3\alpha$. Phương trình thứ nhất trở thành:
$$\sin^6 3\alpha + \cos^6 3\alpha = 1 \Leftrightarrow (\sin^2 3\alpha + \cos^2 3\alpha)^3 - 3\sin^2 3\alpha \cos^2 3\alpha(\sin^2 3\alpha + \cos^2 3\alpha) = 1$$
$$\Leftrightarrow 1 - \frac{3}{4}\sin^2 6\alpha = 1 \Leftrightarrow \sin 6\alpha = 0 \Leftrightarrow \alpha = \frac{k\pi}{6} \quad (k \in \{0, 1, \dots, 11\}).$$
Thay từng giá trị của $\alpha$ ta thu được đúng $12$ nghiệm $(x; y) = \left(\sin\dfrac{k\pi}{6}; \cos\dfrac{k\pi}{6}\right)$ với $k = 0, 1, \dots, 11$.

---

**Thí dụ 7.** Giải hệ phương trình:
$$\begin{cases} \dfrac{2x}{1 - x^2} = y \\ \dfrac{2y}{1 - y^2} = z \\ \dfrac{2z}{1 - z^2} = x. \end{cases}$$

*Lời giải.* Đặt $x = \tan\alpha$ với $\alpha \in \left(-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right)$. Điều kiện xác định của hệ đòi hỏi $x, y, z \notin \{-1, 1\}$, tức $\alpha \notin \left\{\pm\dfrac{\pi}{4}, \pm\dfrac{\pi}{8}, \pm\dfrac{\pi}{16}\right\}$.

Khi đó phương trình thứ nhất và thứ hai của hệ trở thành:
$$\begin{cases} y = \tan 2\alpha \\ z = \tan 4\alpha. \end{cases}$$
Phương trình thứ ba của hệ có dạng:
$$\tan 8\alpha = \tan\alpha \quad \text{hay} \quad \frac{\sin 7\alpha}{\cos 8\alpha \cdot \cos\alpha} = 0.$$
Phương trình cuối cùng trên khoảng $\left(-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right)$ tương đương với hệ:
$$\begin{cases} \sin 7\alpha = 0 \\ \cos 8\alpha \ne 0. \end{cases}$$
Từ đây ta tìm được nghiệm $\alpha = \dfrac{\pi n}{7},\ n \in \mathbb{Z}$. Để nghiệm này cũng thỏa mãn điều kiện ban đầu (và nằm trong khoảng $\left(-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right)$), các giá trị thỏa mãn là:
$$\alpha = 0, \quad \alpha = \pm\frac{\pi}{7}, \quad \alpha = \pm\frac{2\pi}{7}, \quad \alpha = \pm\frac{3\pi}{7}.$$
Từ đó suy ra $7$ nghiệm của hệ phương trình ban đầu là:
$$(0; 0; 0);\quad \left(\tan\frac{\pi}{7}; \tan\frac{2\pi}{7}; \tan\frac{4\pi}{7}\right);\quad \left(\tan\frac{2\pi}{7}; \tan\frac{4\pi}{7}; \tan\frac{8\pi}{7}\right);\quad \left(\tan\frac{3\pi}{7}; \tan\frac{6\pi}{7}; \tan\frac{12\pi}{7}\right);$$
$$\left(-\tan\frac{\pi}{7}; -\tan\frac{2\pi}{7}; -\tan\frac{4\pi}{7}\right);\quad \left(-\tan\frac{2\pi}{7}; -\tan\frac{4\pi}{7}; -\tan\frac{8\pi}{7}\right);\quad \left(-\tan\frac{3\pi}{7}; -\tan\frac{6\pi}{7}; -\tan\frac{12\pi}{7}\right).$$
