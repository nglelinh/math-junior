---
layout: thtt_article
title: "Phương trình lượng giác trong kì thi tuyển sinh đại học năm 1999"
slug: "05-phuong-trinh-luong-giac-trong-ki-thi-tuyen-sinh-dai-hoc-nam-1999"
section: "Dành cho các bạn chuẩn bị thi đại học"
author: "Nguyễn Thanh Giang (GV trường THPT NK Hưng Yên)"
issue: 273
month: "03"
year: 2000
magazine_pages: "5–6"
pages: "5–6"
lang: vi
permalink: /thtt/273/05-phuong-trinh-luong-giac-trong-ki-thi-tuyen-sinh-dai-hoc-nam-1999/
---

Có thể nói không có đề thi tuyển sinh đại học và cao đẳng nào lại không có bài về lượng giác, trong đó phương trình lượng giác (PTLG) là loại toán thường có mặt nhiều hơn cả.

Bài viết này đề cập đến cách giải những bài toán về PTLG trong kì thi tuyển sinh năm 1999 vào các trường Đại học và Cao đẳng. Thông thường có các phương pháp giải như sau:

## Phương pháp 1: Dùng các công thức lượng giác đưa phương trình về dạng tích

### Ví dụ 1 (ĐH Kinh tế quốc dân)

Giải phương trình:
$$\sin^2 x + \sin^2 3x = \cos^2 2x + \cos^2 4x \quad (1)$$

**Lời giải.** Phương trình $(1)$ tương đương với:
$$\frac{1 - \cos 2x}{2} + \frac{1 - \cos 6x}{2} = \frac{1 + \cos 4x}{2} + \frac{1 + \cos 8x}{2}$$
$$\iff \cos 2x + \cos 4x + \cos 6x + \cos 8x = 0$$
$$\iff 2\cos 5x \cos x + 2\cos 5x \cos 3x = 0$$
$$\iff 2\cos 5x (\cos 3x + \cos x) = 0$$
$$\iff 4\cos 5x \cos 2x \cos x = 0$$
$$\iff \left[\begin{array}{l}\cos 5x = 0 \\ \cos 2x = 0 \\ \cos x = 0\end{array}\right. \iff \left[\begin{array}{l}5x = \dfrac{\pi}{2} + k\pi \\ 2x = \dfrac{\pi}{2} + l\pi \\ x = \dfrac{\pi}{2} + n\pi\end{array}\right. \iff \left[\begin{array}{l}x = \dfrac{\pi}{10} + \dfrac{k\pi}{5} \\ x = \dfrac{\pi}{4} + \dfrac{l\pi}{2} \\ x = \dfrac{\pi}{2} + n\pi\end{array}\right. \quad (k, l, n \in \mathbb{Z}).$$

### Ví dụ 2 (ĐH Quốc gia Hà Nội)

Giải phương trình:
$$\cos^6 x + \sin^6 x = 2(\cos^8 x + \sin^8 x) \quad (2)$$

**Lời giải.** Ta có:
$$\begin{aligned}
(2) &\iff \cos^6 x (2\cos^2 x - 1) = \sin^6 x (1 - 2\sin^2 x) \\
&\iff \cos 2x (\sin^6 x - \cos^6 x) = 0 \\
&\iff \cos 2x (\sin^2 x - \cos^2 x)(1 + \sin^2 x \cos^2 x) = 0 \\
&\iff \cos 2x = 0 \\
&\iff 2x = \frac{\pi}{2} + k\pi \iff x = \frac{\pi}{4} + \frac{k\pi}{2} \quad (k \in \mathbb{Z}).
\end{aligned}$$

### Ví dụ 3 (Phân viện Báo chí tuyên truyền)

Giải phương trình lượng giác:
$$8\sqrt{2}\cos^6 x + 2\sqrt{2}\sin^3 x \sin 3x - 6\sqrt{2}\cos^4 x - 1 = 0 \quad (3)$$

**Lời giải.** Ta có:
$$\begin{aligned}
(3) &\iff 2\sqrt{2}\cos^3 x (4\cos^3 x - 3\cos x) + 2\sqrt{2}\sin^3 x \sin 3x - 1 = 0 \\
&\iff 2\cos^2 x \cdot 2\cos x \cos 3x + 2\sin^2 x \cdot 2\sin x \sin 3x = \sqrt{2} \\
&\iff (1 + \cos 2x)(\cos 2x + \cos 4x) + (1 - \cos 2x)(\cos 2x - \cos 4x) = \sqrt{2} \\
&\iff 2(\cos 2x + \cos 2x \cos 4x) = \sqrt{2} \\
&\iff \cos 2x (1 + \cos 4x) = \frac{\sqrt{2}}{2} \\
&\iff \cos 2x \cdot \cos^2 2x = \frac{\sqrt{2}}{4} \\
&\iff \cos 2x = \frac{\sqrt{2}}{2} \iff x = \pm \frac{\pi}{8} + k\pi \quad (k \in \mathbb{Z}).
\end{aligned}$$

## Phương pháp 2: Đặt ẩn phụ đưa PTLG về phương trình đại số

### Ví dụ 4 (Học viện Kĩ thuật mật mã)

Giải phương trình lượng giác:
$$\sin^8 x + \cos^8 x = \frac{17}{32} \quad (4)$$

**Lời giải.** Ta có:
$$(4) \iff \left(\frac{1 - \cos 2x}{2}\right)^4 + \left(\frac{1 + \cos 2x}{2}\right)^4 = \frac{17}{32} \iff \frac{1}{8}(\cos^4 2x + 6\cos^2 2x + 1) = \frac{17}{32}.$$

Đặt $\cos^2 2x = t \in [0; 1]$, ta có:
$$t^2 + 6t + 1 = \frac{17}{4} \iff t^2 + 6t - \frac{13}{4} = 0 \iff \left[\begin{array}{l}t = \dfrac{1}{2} \\ t = -\dfrac{13}{2}\end{array}\right.$$

Vì $t \in [0; 1]$ nên $t = \dfrac{1}{2}$:
$$\iff \cos^2 2x = \frac{1}{2} \iff \frac{\cos 4x + 1}{2} = \frac{1}{2} \iff \cos 4x = 0 \iff 4x = \frac{\pi}{2} + k\pi \iff x = \frac{\pi}{8} + k\frac{\pi}{4} \quad (k \in \mathbb{Z}).$$

### Ví dụ 5 (ĐH Nông nghiệp 1)

Giải phương trình lượng giác:
$$2\sin^3 x - \cos 2x + \cos x = 0 \quad (5)$$

**Lời giải.** Ta có:
$$\begin{aligned}
(5) &\iff 2(1 - \cos^2 x)\sin x + 2 - 2\cos^2 x + \cos x - 1 = 0 \\
&\iff (1 - \cos x)\big[2(1 + \cos x)\sin x + 2(1 + \cos x) - 1\big] = 0 \\
&\iff (1 - \cos x)(2\sin x + 2\cos x + 2\sin x \cos x + 1) = 0 \\
&\iff \left[\begin{array}{l}\cos x = 1 \iff x = k2\pi \quad (k \in \mathbb{Z}) \\ 2\sin x + 2\cos x + 2\sin x \cos x + 1 = 0 \quad (*)\end{array}\right.
\end{aligned}$$

Giải $(*)$: Đặt $\sin x + \cos x = t$ ($|t| \le \sqrt{2}$) thì phương trình $(*)$ trở thành:
$$2t + t^2 - 1 + 1 = 0 \iff t^2 + 2t = 0 \iff \left[\begin{array}{l}t = 0 \\ t = -2 \text{ (loại)}\end{array}\right. \iff \sin x = -\cos x \iff x = -\frac{\pi}{4} + n\pi \quad (n \in \mathbb{Z}).$$

Vậy nghiệm của phương trình là $x = -\dfrac{\pi}{4} + n\pi$; $x = k2\pi$ ($n, k \in \mathbb{Z}$).

## Phương pháp 3: Quy PTLG về việc giải hệ phương trình lượng giác bằng cách đánh giá, so sánh, sử dụng bất đẳng thức

### Ví dụ 6 (ĐH Tài chính kế toán)

Giải phương trình:
$$\pi^{|\sin\sqrt{x}|} = |\cos x| \quad (6)$$

**Lời giải.** Điều kiện: $x \ge 0$.

Do $|\sin\sqrt{x}| \ge 0$ nên $\pi^{|\sin\sqrt{x}|} \ge \pi^0 = 1$, mà $|\cos x| \le 1$. Do đó:
$$(6) \iff \begin{cases}|\sin\sqrt{x}| = 0 \\ |\cos x| = 1\end{cases} \iff \begin{cases}\sqrt{x} = k\pi \quad (k \in \mathbb{Z}^+) \\ x = n\pi \quad (n \in \mathbb{Z})\end{cases} \iff \begin{cases}x = k^2 \pi^2 \\ x = n\pi\end{cases} \iff \begin{cases}k^2 \pi = n \\ x = n\pi\end{cases} \iff \begin{cases}k = n = 0 \\ x = 0\end{cases}$$
(vì $k, n \in \mathbb{Z}^+$).

Vậy phương trình có nghiệm duy nhất $x = 0$.

## Phương pháp 4: Sử dụng tính chất hàm số

### Ví dụ 7 (ĐH Sư phạm 2)

Giải phương trình: $1 - \dfrac{x^2}{2} = \cos x$.

**Lời giải.** Đặt $f(x) = \cos x + \dfrac{x^2}{2}$.

Dễ thấy $f(x) = f(-x)$ $\forall x \in \mathbb{R}$, do đó $f(x)$ là hàm chẵn, vì vậy trước hết ta chỉ xét với $x \ge 0$.

Ta có $f'(x) = -\sin x + x$, $f''(x) = -\cos x + 1 \ge 0$ $\forall x \ge 0$ $\Rightarrow f'(x)$ là hàm đồng biến, do đó $f'(x) \ge f'(0) = 0$ với $x \ge 0$ $\Rightarrow f(x)$ đồng biến với $x \ge 0$.

Mặt khác ta thấy $f(0) = 1$, do đó $x = 0$ là nghiệm duy nhất của phương trình. *(Ghi chú: Bản in gốc có lỗi đánh máy ở $f'(x) = \sin x + x$ và $f(0) = 0$; theo cách đặt $f(x) = \cos x + \frac{x^2}{2} - 1$ ta có $f'(x) = x - \sin x$ và $f(0) = 0$.)*

### Ví dụ 8 (ĐH Bách Khoa)

Với $n$ là số tự nhiên bất kì lớn hơn $2$, tìm $x$ thuộc khoảng $\left(0, \dfrac{\pi}{2}\right)$ thỏa mãn phương trình:
$$\sin^n x + \cos^n x = 2^{\frac{2 - n}{2}}.$$

**Lời giải.** Đặt $f(x) = \sin^n x + \cos^n x$, ta có:
$$f'(x) = n\cos x \sin^{n-1} x - n\sin x \cos^{n-1} x = n\sin x \cos x (\sin^{n-2} x - \cos^{n-2} x).$$

Lập bảng biến thiên của $f(x)$ trên $\left(0; \dfrac{\pi}{2}\right)$, ta có $\min f(x) = f\left(\dfrac{\pi}{4}\right) = 2^{\frac{2-n}{2}}$ và $x = \dfrac{\pi}{4}$ là nghiệm duy nhất của phương trình đã cho.

## Bài tập tự luyện

Sau đây mời các bạn giải một số đề thi tuyển sinh đại học năm 1999 bằng cách sử dụng các phương pháp trình bày ở trên:

Giải các phương trình:

1. $\cos^3 x + \cos^2 x + 2\sin x - 2 = 0$ *(Học viện Ngân hàng)*  
   *ĐS:* $x = k2\pi$; $x = \dfrac{\pi}{2} + n2\pi$.

2. $\operatorname{tg} x \sin^2 x - 2\sin^2 x = 3(\cos 2x + \sin x \cos x)$ *(ĐH Mỏ - Địa chất)*  
   *ĐS:* $x = -\dfrac{\pi}{4} + k\pi$; $x = \pm \dfrac{\pi}{3} + n\pi$.

3. $2\sin 3x - \dfrac{1}{\sin x} = 2\cos 3x + \dfrac{1}{\cos x}$ *(ĐH Thương mại)*  
   *ĐS:* $x = \pm \dfrac{\pi}{4} + \dfrac{k\pi}{4}$; $x = -\dfrac{\pi}{12} + n\pi$; $x = \dfrac{7\pi}{12} + m\pi$.

4. $|\sin x - \cos x| + |\cos x + \sin x| = 2$ *(ĐH Quốc gia Hà Nội)*  
   *ĐS:* $x = \dfrac{k\pi}{2}$.

5. $4(\sin 3x - \cos 2x) = 5(\sin x - 1)$ *(ĐH Luật Hà Nội)*  
   *ĐS:* $\left[\begin{array}{l}x = \dfrac{\pi}{2} + k2\pi \\ x = \arcsin\left(-\dfrac{1}{4}\right) + n2\pi \\ x = \pi - \arcsin\left(-\dfrac{1}{4}\right) + l2\pi\end{array}\right.$

6. $\sin x - 4\sin^3 x + \cos x = 0$ *(ĐH Y Khoa Hà Nội)*  
   *ĐS:* $x = \dfrac{\pi}{4} + k\pi$.

7. $\sin\left(3x - \dfrac{\pi}{4}\right) = \sin 2x \sin\left(x + \dfrac{\pi}{4}\right)$ *(Học viện Công nghệ bưu chính viễn thông)*  
   *ĐS:* $x = \dfrac{\pi}{4} + \dfrac{k\pi}{2}$.

8. $\log_x(\cos x - \sin x) + \log_{1/x}(\cos x + \cos 2x) = 0$ *(ĐH Xây dựng)*  
   *ĐS:* $x = -\dfrac{\pi}{6} + k2\pi$ với $k \in \mathbb{Z}^+$.
