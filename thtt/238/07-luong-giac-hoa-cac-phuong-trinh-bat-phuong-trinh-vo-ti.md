---
layout: thtt_article
title: "Lượng giác hóa các phương trình, bất phương trình vô tỉ"
slug: "07-luong-giac-hoa-cac-phuong-trinh-bat-phuong-trinh-vo-ti"
section: "Dành cho các bạn chuẩn bị thi vào Đại học"
author: "Mai Thắng (Khánh Hòa)"
issue: 238
month: "04"
year: 1997
magazine_pages: "16, Bìa 3"
pages: "16, Bìa 3"
lang: vi
permalink: /thtt/238/07-luong-giac-hoa-cac-phuong-trinh-bat-phuong-trinh-vo-ti/
---

Tiếp nối bài viết về phương pháp lượng giác ở THTT số 232 (10/1996) của tác giả Phạm Bảo, bài viết này tập trung vào kĩ thuật lượng giác hóa để giải các phương trình, bất phương trình và hệ phương trình vô tỉ — tận dụng các công thức lượng giác để khử dấu căn thức một cách thuận lợi.

### Bài toán 1

Giải và biện luận phương trình theo tham số $a$:
$$\sqrt{a + x} = a - \sqrt{a - x} \quad (1)$$

**Bài giải.** Ta có:
$$(1) \iff \sqrt{a + x} + \sqrt{a - x} = a \quad (2)$$
Điều kiện: $\begin{cases} -a \le x \le a \\ a \ge 0 \end{cases}$ $(3)$.

1. Khi $a = 0$: $(2) \iff \sqrt{x} + \sqrt{-x} = 0 \iff x = 0$.
2. Khi $a > 0$: $(3) \iff -1 \le \dfrac{x}{a} \le 1$. Đặt $x = a\cos\varphi$ với $\varphi \in [0, \pi]$ $(4)$. Khi đó:
$$(2) \iff \sqrt{a(1 + \cos\varphi)} + \sqrt{a(1 - \cos\varphi)} = a \iff \cos\left(\frac{\varphi}{2} - \frac{\pi}{4}\right) = \frac{\sqrt{a}}{2} \quad (5)$$
Vì $\varphi \in [0, \pi] \implies \dfrac{\sqrt{2}}{2} \le \cos\left(\dfrac{\varphi}{2} - \dfrac{\pi}{4}\right) \le 1$, nên $(5)$ có nghiệm khi và chỉ khi:
$$\frac{\sqrt{2}}{2} \le \frac{\sqrt{a}}{2} \le 1 \iff 2 \le a \le 4.$$
Khi đó nghiệm của $(1)$ được xác định từ $(4)$ và $(5)$ như sau:
$$x = a\cos\varphi = a\sin\left(\frac{\pi}{2} - \varphi\right) = -2a\sin\left(\frac{\varphi}{2} - \frac{\pi}{4}\right)\cos\left(\frac{\varphi}{2} - \frac{\pi}{4}\right)$$
$$= \pm 2a\cos\left(\frac{\varphi}{2} - \frac{\pi}{4}\right)\sqrt{1 - \cos^2\left(\frac{\varphi}{2} - \frac{\pi}{4}\right)} = \pm \frac{a}{2}\sqrt{a(4 - a)}.$$

**Kết luận:**
- Nếu $a = 0$: $(1)$ có nghiệm $x = 0$.
- Nếu $2 \le a \le 4$: $(1)$ có nghiệm $x = \pm\dfrac{a}{2}\sqrt{a(4 - a)}$.
- Nếu $a < 0$, $0 < a < 2$ hoặc $a > 4$: $(1)$ vô nghiệm.

### Bài toán 2

Giải và biện luận phương trình theo tham số $m$:
$$2\sqrt{m + x} - \sqrt{m - x} = \sqrt{m - x} + \sqrt{x(m + x)} \quad (1)$$

**Bài giải.** Điều kiện:
$$\begin{cases} m + x \ge 0 \\ m - x \ge 0 \\ x(m + x) \ge 0 \end{cases} \iff \begin{cases} -m \le x \le m \\ x \ge 0,\ m \ge 0 \end{cases} \iff 0 \le x \le m \quad (2)$$

1. Khi $m = 0$: $(1) \iff 2\sqrt{x} - \sqrt{-x} = \sqrt{-x} + \sqrt{x^2} \iff x = 0$.
2. Khi $m > 0$: $(2) \iff 0 \le \dfrac{x}{m} \le 1$. Đặt $x = m\cos\alpha$, $\alpha \in \left[0, \dfrac{\pi}{2}\right]$ $(3)$. Khi đó:
$$(1) \iff 2\sqrt{m(1 + \cos\alpha)} - \sqrt{m(1 - \cos\alpha)} = \sqrt{m(1 - \cos\alpha)} + \sqrt{m^2\cos\alpha(1 + \cos\alpha)}$$
*(Lưu ý: với biến đổi rút $\sqrt{m}$ hai vế, phương trình đưa về dạng đẳng thức theo $\alpha$ như dưới đây khi hệ số $m = 1$ hoặc tương ứng theo bản in gốc)*:
$$2\sqrt{1 + \cos\alpha} - \sqrt{1 - \cos\alpha} = \sqrt{1 - \cos\alpha} + \sqrt{\cos\alpha(1 + \cos\alpha)}$$
$$\iff 4(1 + \cos\alpha) - 4\sqrt{(1 + \cos\alpha)(1 - \cos\alpha)} = \sqrt{\cos\alpha(1 + \cos\alpha)} \quad \text{(sau chuyển vế và rút gọn)}$$
$$\iff 4\left(\sqrt{1 + \cos\alpha} - \sqrt{1 - \cos\alpha}\right) = \sqrt{\cos\alpha} \iff 32 - \cos\alpha = 32\sqrt{1 - \cos^2\alpha}$$
$$\iff 1025\cos^2\alpha - 64\cos\alpha = 0 \iff \left[\begin{array}{l} \cos\alpha = 0 \\ \cos\alpha = \dfrac{64}{1025}. \end{array}\right.$$

Lúc đó $(3)$ cho nghiệm $x = 0$ hoặc $x = \dfrac{64m}{1025}$. *(Chú thích biên tập: bản in gốc in nhầm thành $\frac{64a}{1025}$ theo tên tham số ở Bài toán 1.)*

**Kết luận:**
- Nếu $m \ge 0$: $(1)$ có nghiệm $x = 0$ hoặc $x = \dfrac{64m}{1025}$.
- Nếu $m < 0$: $(1)$ vô nghiệm.

### Bài toán 3

Giải bất phương trình:
$$\sqrt{1 + x} + \sqrt{1 - x} \le 2 - \frac{x^2}{4} \quad (1)$$

**Bài giải.** Điều kiện $-1 \le x \le 1$. Đặt $x = \cos\alpha$, $\alpha \in [0, \pi]$. Khi đó:
$$(1) \iff \sqrt{1 + \cos\alpha} + \sqrt{1 - \cos\alpha} \le 2 - \frac{\cos^2\alpha}{4}$$
$$\iff 2\cos\left(\frac{\alpha}{2} - \frac{\pi}{4}\right) \le 2 - \sin^2\left(\frac{\alpha}{2} - \frac{\pi}{4}\right)\cos^2\left(\frac{\alpha}{2} - \frac{\pi}{4}\right)$$
$$\iff \cos^4\left(\frac{\alpha}{2} - \frac{\pi}{4}\right) - \cos^2\left(\frac{\alpha}{2} - \frac{\pi}{4}\right) - 2\cos\left(\frac{\alpha}{2} - \frac{\pi}{4}\right) + 2 \ge 0$$
$$\iff \left[\cos\left(\frac{\alpha}{2} - \frac{\pi}{4}\right) - 1\right]^2\left[\cos^2\left(\frac{\alpha}{2} - \frac{\pi}{4}\right) + 2\cos\left(\frac{\alpha}{2} - \frac{\pi}{4}\right) + 2\right] \ge 0 \quad (2)$$

Chú ý $\cos^2\left(\dfrac{\alpha}{2} - \dfrac{\pi}{4}\right) + 2\cos\left(\dfrac{\alpha}{2} - \dfrac{\pi}{4}\right) + 2 > 0$ với mọi $\alpha \in [0, \pi]$, nên bất phương trình $(2)$ luôn đúng với mọi $\alpha \in [0, \pi]$.

**Kết luận:** Nghiệm của bất phương trình $(1)$ là $-1 \le x \le 1$.

### Bài toán 4

Xác định tham số $a$ để bất phương trình sau có nghiệm:
$$\sqrt{a + \sqrt{x}} + \sqrt{a - \sqrt{x}} \le 2 \quad (1)$$

**Bài giải.** Ta thấy $(1)$ chỉ cần xét khi $a \ge 0$.

1. Khi $a = 0$: $\sqrt{\sqrt{x}} + \sqrt{-\sqrt{x}} \le 2 \iff x = 0$.
2. Khi $a > 0$: điều kiện $\begin{cases} x \ge 0 \\ \sqrt{x} \le a \end{cases} \iff \begin{cases} x \ge 0 \\ 0 \le \dfrac{\sqrt{x}}{a} \le 1. \end{cases}$
Đặt $\sqrt{x} = a\cos\varphi$, $\varphi \in \left[0, \dfrac{\pi}{2}\right]$. Khi đó:
$$(1) \iff \sqrt{a(1 + \cos\varphi)} + \sqrt{a(1 - \cos\varphi)} \le 2 \iff \cos\left(\frac{\varphi}{2} - \frac{\pi}{4}\right) \le \frac{1}{\sqrt{a}} \quad (2)$$
Với $0 \le \varphi \le \dfrac{\pi}{2} \implies \dfrac{1}{\sqrt{2}} \le \cos\left(\dfrac{\varphi}{2} - \dfrac{\pi}{4}\right) \le 1$. Vậy $(2)$ có nghiệm khi và chỉ khi:
$$\frac{1}{\sqrt{a}} \ge \frac{1}{\sqrt{2}} \iff 0 < a \le 2.$$

**Kết luận:** Bất phương trình $(1)$ có nghiệm $\iff 0 \le a \le 2$.

### Bài toán 5

Giải và biện luận hệ phương trình theo $a$:
$$\begin{cases} \sqrt{x} + \sqrt{y} = a \\ x + y - \sqrt{xy} = a \end{cases} \quad (1)$$

**Bài giải.** Điều kiện $x, y \ge 0$ $(2)$. Từ phương trình thứ nhất thấy ngay với $a < 0$ thì hệ vô nghiệm. Khi $a \ge 0$:

1. Khi $a = 0$: $(1) \iff \begin{cases} \sqrt{x} + \sqrt{y} = 0 \\ x + y - \sqrt{xy} = 0 \end{cases} \iff x = y = 0$.
2. Khi $a > 0$: $(1) \iff \begin{cases} \sqrt{x}/a + \sqrt{y}/a = 1 \\ x + y - \sqrt{xy} = a. \end{cases}$
Đặt $\sqrt{x} = a\sin^2\varphi$, $\sqrt{y} = a\cos^2\varphi$ với $\varphi \in \left[0, \dfrac{\pi}{2}\right]$. Thay vào phương trình thứ hai:
$$a^2(\sin^4\varphi + \cos^4\varphi - \sin^2\varphi\cos^2\varphi) = a \iff \cos 4\varphi = \frac{8 - 5a}{3a}, \quad \varphi \in \left[0, \frac{\pi}{2}\right] \quad (3)$$
Vì $\varphi \in \left[0, \dfrac{\pi}{2}\right] \implies -1 \le \cos 4\varphi \le 1$, nên $(3)$ có nghiệm khi và chỉ khi:
$$-1 \le \frac{8 - 5a}{3a} \le 1 \iff 1 \le a \le 4.$$
Khi đó, từ $\cos 4\varphi = 2(1 - 2\sin^2\varphi)^2 - 1 = \dfrac{8 - 5a}{3a}$ ta rút ra:
$$\sin^2\varphi = \frac{1 \pm \sqrt{\dfrac{4 - a}{3a}}}{2},$$
nên:
$$(3) \iff \begin{cases} 1 \le a \le 4 \\ \sqrt{x} = a\sin^2\varphi = \dfrac{3a \pm \sqrt{3a(4 - a)}}{6} \\ \sqrt{y} = a - \sqrt{x} = \dfrac{3a \mp \sqrt{3a(4 - a)}}{6}. \end{cases}$$

**Kết luận:**
1. Khi $a < 0$, $0 < a < 1$ hoặc $a > 4$: $(1)$ vô nghiệm.
2. Khi $a = 0$: $(1)$ có nghiệm duy nhất $x = y = 0$.
3. Khi $a = 1$: $(1)$ có nghiệm $(x, y) = (1, 0)$ hoặc $(x, y) = (0, 1)$.
4. Khi $a = 4$: $(1)$ có nghiệm duy nhất $x = y = 4$.
5. Khi $1 < a < 4$: $(1)$ có $2$ nghiệm:
$$\begin{cases} x = \dfrac{\left[3a + \sqrt{3a(4 - a)}\right]^2}{36} \\ y = \dfrac{\left[3a - \sqrt{3a(4 - a)}\right]^2}{36} \end{cases} \qquad \text{hoặc} \qquad \begin{cases} x = \dfrac{\left[3a - \sqrt{3a(4 - a)}\right]^2}{36} \\ y = \dfrac{\left[3a + \sqrt{3a(4 - a)}\right]^2}{36}. \end{cases}$$

### Bài tập tự luyện

1. Giải các bất phương trình:
   a) $\sqrt{1 + x} - \sqrt{1 - x} \le x$.
   b) $\dfrac{1}{1 - x^2} > \dfrac{3x}{\sqrt{1 - x^2}} - 1$.
2. Tìm $m$ để các phương trình, bất phương trình có nghiệm:
   a) $\sqrt{3 + x} + \sqrt{6 - x} - \sqrt{(3 + x)(6 - x)} = m$.
   b) $3x + \sqrt{9 - x^2} + 2x\sqrt{9 - x^2} = 3m$.
   c) $\sqrt{x + 1} - \sqrt{4 - x} > m$.
   d) $\sqrt{m - x} + \sqrt{m + x} > m$.
3. Giải và biện luận theo tham số $b$:
   a) $\sqrt{1 + bx} - \sqrt{1 - bx} = x$.
