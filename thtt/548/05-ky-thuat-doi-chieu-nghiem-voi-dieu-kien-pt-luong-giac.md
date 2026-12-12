---
layout: thtt_article
title: "Kỹ thuật đối chiếu nghiệm với điều kiện trong giải phương trình lượng giác có ẩn ở mẫu"
slug: "05-ky-thuat-doi-chieu-nghiem-voi-dieu-kien-pt-luong-giac"
section: "Diễn đàn Dạy học Toán"
author: "Võ Thanh Giang (GV THPT Nguyễn Hữu Cảnh, An Giang)"
issue: 548
month: 2
year: 2023
magazine_pages: "17–21"
pages: "17–21"
lang: vi
permalink: /thtt/548/05-ky-thuat-doi-chieu-nghiem-voi-dieu-kien-pt-luong-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/548/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn Dạy học Toán">
</figure>

## 1. Ý tưởng xuất phát

Xét hàm số lượng giác $y = f(x)$ có chu kì $T$. Nếu $x = \alpha + \dfrac{k}{m}T$ thuộc tập xác định của hàm số đang xét, với $k \in \mathbb{Z}$, $m \in \mathbb{N}^*$, $m \le k$, $\alpha \in \mathbb{R}$ thì ta có:

$$x = \alpha + \frac{k}{m}T = \alpha + \frac{mq + r}{m}T = \alpha + \frac{rT}{m} + qT \quad (q \in \mathbb{Z} \text{ và } r = \overline{0;\dots;m-1})$$

$$\Rightarrow f\!\left(\alpha + \frac{k}{m}T\right) = f\!\left(\alpha + \frac{rT}{m} + qT\right) = f\!\left(\alpha + \frac{rT}{m}\right).$$

Do đó để kiểm tra một công thức nghiệm $x = \alpha + \dfrac{k}{m}T$ của một phương trình lượng giác có thỏa mãn điều kiện $f(x) \ne 0$ không, ta có thể viết công thức nghiệm đó lại theo chu kì của hàm số $y = f(x)$ rồi thử lại. Bài viết này trình bày cách đối chiếu nghiệm với điều kiện theo hướng này.

## 2. Một số thí dụ minh họa

**Thí dụ 1.** *Giải phương trình:* $\dfrac{\cos x - 1}{\cos\frac{x}{2} - 1} = 0$.

*Lời giải.* ĐK: $\cos\dfrac{x}{2} - 1 \ne 0$. Hàm số $y = \cos\dfrac{x}{2} - 1$ có chu kì $T = \dfrac{2\pi}{\frac{1}{2} } = 4\pi$. Khi đó:

$$\frac{\cos x - 1}{\cos\frac{x}{2} - 1} = 0 \Leftrightarrow \cos x - 1 = 0 \Leftrightarrow \cos x = 1$$

$$\Leftrightarrow x = k2\pi = \frac{k}{2}\cdot 4\pi\ (k \in \mathbb{Z}) \Leftrightarrow x = \frac{2m + r}{2}\cdot 4\pi \Leftrightarrow x = r2\pi + m4\pi\ (m \in \mathbb{Z}, r = 0; 1)$$

$$\Leftrightarrow \left[\begin{array}{l} x = m4\pi \\ x = 2\pi + m4\pi \end{array}\right.\ (m \in \mathbb{Z}).$$

Thay $x = 0$ và $x = 2\pi$ vào $y = \cos\dfrac{x}{2} - 1$, ta thấy chỉ có $x = 2\pi$ thì $y = \cos\dfrac{x}{2} - 1 \ne 0$. Do đó, phương trình có các nghiệm là $x = 2\pi + m4\pi = (2m + 1)2\pi,\ m \in \mathbb{Z}$.

---

**Thí dụ 2.** *Giải phương trình:* $\dfrac{\sin x \cot 5x}{\cos 9x} = 1$.

*Lời giải.* ĐK: $\begin{cases} \sin 5x \ne 0 \\ \cos 9x \ne 0 \end{cases} \Leftrightarrow \sin 5x \cos 9x \ne 0$ $(*)$.

Vì $y = \sin 5x$ có chu kì $T_1 = \dfrac{2\pi}{5}$ và $y = \cos 9x$ có chu kì $T_2 = \dfrac{2\pi}{9}$ nên $y = \sin 5x \cos 9x$ có chu kì $T = m_1 \cdot \dfrac{2\pi}{5} = m_2 \cdot \dfrac{2\pi}{9}$ ($m_1, m_2 \in \mathbb{N}^*$, $\text{ƯCLN}(m_1, m_2) = 1$) $\Rightarrow m_1 = 5, m_2 = 9 \Rightarrow T = 2\pi$.

Biến đổi PT về dạng: $\cos 5x \sin x = \cos 9x \sin 5x \Leftrightarrow \dfrac{1}{2}(\sin 6x - \sin 4x) = \dfrac{1}{2}(\sin 14x - \sin 4x) \Leftrightarrow \sin 14x = \sin 6x$

$$\Leftrightarrow \left[\begin{array}{l} 14x = 6x + k2\pi \\ 14x = \pi - 6x + k2\pi \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = \dfrac{k\pi}{4} = \dfrac{k}{8}\cdot 2\pi \\ x = \dfrac{\pi}{20} + \dfrac{k\pi}{10} = \dfrac{\pi}{20} + \dfrac{k}{20}\cdot 2\pi \end{array}\right.\ (k \in \mathbb{Z})$$

$$\Leftrightarrow \left[\begin{array}{l} x = \dfrac{8m + r}{8}\cdot 2\pi\ (r = 0; 1; \dots; 7) \\ x = \dfrac{\pi}{20} + \dfrac{20m + r'}{20}\cdot 2\pi\ (r' = 0; 1; \dots; 19) \end{array}\right.,\ m \in \mathbb{Z} \Leftrightarrow \left[\begin{array}{l} x = \dfrac{r\pi}{4} + m2\pi\ (r = 0; 1; \dots; 7) \\ x = \dfrac{\pi}{20} + \dfrac{r'\pi}{10} + m2\pi\ (r' = 0; 1; \dots; 19) \end{array}\right.,\ m \in \mathbb{Z}.$$

- Thay $x = \dfrac{r\pi}{4}$ ($r = 0; 1; \dots; 7$) vào $y = \sin 5x \cos 9x$ ta thấy ứng với $r = 1; 3; 5; 7$ thì $\sin 5x \cos 9x \ne 0$. Do đó $x = \dfrac{\pi}{4} + m2\pi$; $x = \dfrac{3\pi}{4} + m2\pi$; $x = \dfrac{5\pi}{4} + m2\pi$; $x = \dfrac{7\pi}{4} + m2\pi$ ($m \in \mathbb{Z}$) là các nghiệm của phương trình đã cho.
- Thay $x = \dfrac{\pi}{20} + \dfrac{r'\pi}{10}$ ($r' = 0; 1; \dots; 19$) vào $y = \sin 5x \cos 9x$ ta thấy ứng tất cả các giá trị đó thì $\sin 5x \cos 9x \ne 0$. Do đó, $x = \dfrac{\pi}{20} + \dfrac{k\pi}{10}$ (viết gọn) là các nghiệm của phương trình đã cho.

Vậy PT đã cho có các nghiệm là: $x = \dfrac{\pi}{4} + m2\pi$; $x = \dfrac{3\pi}{4} + m2\pi$; $x = \dfrac{5\pi}{4} + m2\pi$; $x = \dfrac{7\pi}{4} + m2\pi$ ($m \in \mathbb{Z}$) và $x = \dfrac{\pi}{20} + \dfrac{k\pi}{10}$ ($k \in \mathbb{Z}$).

---

**Thí dụ 3.** *Giải phương trình:* $\cot x = \tan x + \dfrac{2\cos 4x}{\sin 2x}$.

*Lời giải.* ĐK: $\sin 2x \ne 0$. Hàm số $y = \sin 2x$ có chu kì $T = \dfrac{2\pi}{2} = \pi$. Khi đó:

$$\cot x = \tan x + \frac{2\cos 4x}{\sin 2x} \Leftrightarrow \cot x - \tan x = \frac{2\cos 4x}{\sin 2x} \Leftrightarrow \frac{2\cos 2x}{\sin 2x} = \frac{2\cos 4x}{\sin 2x} \Leftrightarrow \cos 4x = \cos 2x$$

$$\Leftrightarrow \left[\begin{array}{l} x = k\pi \\ x = \dfrac{k}{3}\pi \end{array}\right.\ (k \in \mathbb{Z}) \Leftrightarrow \left[\begin{array}{l} x = k\pi \\ x = \left(\dfrac{3m + r}{3}\right)\pi \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = k\pi \\ x = \dfrac{r\pi}{3} + m\pi \end{array}\right.\ (k, m \in \mathbb{Z}; r = 0; 1; 2) \Leftrightarrow \left[\begin{array}{l} x = m\pi \\ x = \dfrac{\pi}{3} + m\pi \\ x = \dfrac{2\pi}{3} + m\pi \end{array}\right.\ (m \in \mathbb{Z}).$$

Thay $x = 0$; $x = \dfrac{\pi}{3}$; $x = \dfrac{2\pi}{3}$ vào $y = \sin 2x$, ta thấy chỉ có $x = \dfrac{\pi}{3}$; $x = \dfrac{2\pi}{3}$ thì $y = \sin 2x \ne 0$. Do đó PT có các nghiệm là $x = \dfrac{\pi}{3} + m\pi$; $x = \dfrac{2\pi}{3} + m\pi$ ($m \in \mathbb{Z}$).

---

**Thí dụ 4.** *Giải phương trình:* $2\tan 3x + \cot 2x = \tan x + \dfrac{2}{\sin 4x}$.

*Lời giải.* ĐK: $\cos x \cos 3x \sin 2x \sin 4x \ne 0$.

Vì $y = \cos x$ có chu kì $T_1 = 2\pi$, $y = \cos 3x$ có chu kì $T_2 = \dfrac{2\pi}{3}$, $y = \sin 2x$ có chu kì $T_3 = \pi$, $y = \sin 4x$ có chu kì $T_4 = \dfrac{\pi}{2}$ nên $y = \cos 3x \sin 2x \sin 4x$ (và cả tích với $\cos x$) có chu kì $T = m_1 \cdot 2\pi = m_2 \cdot \dfrac{2\pi}{3} = m_3 \cdot \pi = m_4 \cdot \dfrac{\pi}{2}$ ($m_1, m_2, m_3, m_4 \in \mathbb{N}^*$, $(m_1, m_2, m_3, m_4) = 1$) $\Rightarrow m_1 = 1, m_2 = 3, m_3 = 2, m_4 = 4 \Rightarrow T = 2\pi$.

Khi đó:

$$2\tan 3x + \cot 2x = \tan x + \frac{2}{\sin 4x} \Leftrightarrow (\tan 3x + \cot 2x) + (\tan 3x - \tan x) = \frac{2}{\sin 4x}$$

$$\Leftrightarrow \frac{\cos x}{\cos 3x \sin 2x} + \frac{\sin 2x}{\cos 3x \cos x} = \frac{2}{\sin 4x} \Leftrightarrow 2\cos x \cos 2x + 2\sin 4x \sin x = 2\cos 3x$$

$$\Leftrightarrow \cos 3x + \cos x + 2\sin 4x \sin x = 2\cos 3x \Leftrightarrow 2\sin 4x \sin x = \cos 3x - \cos x$$

$$\Leftrightarrow 4\cos 2x \sin 2x \sin x = -2\sin 2x \sin x \Leftrightarrow \cos 2x = -\frac{1}{2} \Leftrightarrow \cos 2x = \cos\frac{2\pi}{3}$$

$$\Leftrightarrow \left[\begin{array}{l} 2x = \dfrac{2\pi}{3} + k2\pi \\ 2x = -\dfrac{2\pi}{3} + k2\pi \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = \dfrac{\pi}{3} + \dfrac{k}{2}\cdot 2\pi \\ x = -\dfrac{\pi}{3} + \dfrac{k}{2}\cdot 2\pi \end{array}\right.\ (k \in \mathbb{Z}) \Leftrightarrow \left[\begin{array}{l} x = \dfrac{\pi}{3} + m2\pi \\ x = \dfrac{4\pi}{3} + m2\pi \\ x = -\dfrac{\pi}{3} + m2\pi \\ x = \dfrac{2\pi}{3} + m2\pi \end{array}\right.\ (m \in \mathbb{Z}).$$

Thay $x = \dfrac{\pi}{3}$; $x = \dfrac{4\pi}{3}$; $x = -\dfrac{\pi}{3}$; $x = \dfrac{2\pi}{3}$ vào $y = \cos x \cos 3x \sin 2x \sin 4x$, ta thấy các giá trị đều làm $y \ne 0$. Vậy PT có các nghiệm là: $x = \dfrac{\pi}{3} + m2\pi$; $x = \dfrac{4\pi}{3} + m2\pi$; $x = -\dfrac{\pi}{3} + m2\pi$; $x = \dfrac{2\pi}{3} + m2\pi$ ($m \in \mathbb{Z}$).

---

**Thí dụ 5.** *Giải phương trình:* $\dfrac{4\cos^3 x + 2\cos^2 x(2\sin x - 1) - \sin 2x - 2(\sin x + \cos x)}{2\sin^2 x - 1} = 0$.

*Lời giải.* ĐK: $2\sin^2 x - 1 \ne 0 \Leftrightarrow \cos 2x \ne 0$. Hàm số $y = \cos 2x$ có chu kì $T = \pi$. Khi đó phương trình tương đương với:

$$4\cos^3 x + 4\cos^2 x \sin x - 2\cos^2 x - 2\sin x \cos x - 2(\sin x + \cos x) = 0$$

$$\Leftrightarrow 4\cos^2 x(\sin x + \cos x) - 2\cos x(\cos x + \sin x) - 2(\sin x + \cos x) = 0$$

$$\Leftrightarrow 2(\sin x + \cos x)(2\cos^2 x - \cos x - 1) = 0 \Leftrightarrow \left[\begin{array}{l} \sin x + \cos x = 0 \\ \cos x = 1 \\ \cos x = -\dfrac{1}{2} \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = -\dfrac{\pi}{4} + k\pi \\ x = k2\pi \\ x = \pm\dfrac{2\pi}{3} + k2\pi \end{array}\right.\ (k \in \mathbb{Z}).$$

Thay $x = -\dfrac{\pi}{4}$; $x = 0$; $x = \dfrac{2\pi}{3}$; $x = -\dfrac{2\pi}{3}$ vào $y = \cos 2x$, chỉ có $x = 0$; $x = \dfrac{2\pi}{3}$; $x = -\dfrac{2\pi}{3}$ thì $y = \cos 2x \ne 0$. Do đó PT có các nghiệm là: $x = k2\pi$; $x = \pm\dfrac{2\pi}{3} + k2\pi$ ($k \in \mathbb{Z}$).

---

**Thí dụ 6.** *Giải phương trình:* $\dfrac{2(\sin^6 x + \cos^6 x) - \sin x \cos x}{\sqrt{2} - 2\sin x} = 0$.

*Lời giải.* ĐK: $\sqrt{2} - 2\sin x \ne 0$. Hàm số $y = \sqrt{2} - 2\sin x$ có chu kì $T = 2\pi$. Khi đó phương trình tương đương với:

$$2(\sin^6 x + \cos^6 x) - \sin x \cos x = 0 \Leftrightarrow 2\!\left(1 - \frac{3}{4}\sin^2 2x\right) - \frac{1}{2}\sin 2x = 0$$

$$\Leftrightarrow 3\sin^2 2x + \sin 2x - 4 = 0 \Leftrightarrow \sin 2x = 1 \Leftrightarrow 2x = \frac{\pi}{2} + k2\pi$$

$$\Leftrightarrow x = \frac{\pi}{4} + k\pi = \frac{\pi}{4} + \frac{k}{2}\cdot 2\pi\ (k \in \mathbb{Z}) \Leftrightarrow x = \frac{\pi}{4} + \frac{2m + r}{2}\cdot 2\pi\ (m \in \mathbb{Z}, r = 0; 1) \Leftrightarrow \left[\begin{array}{l} x = \dfrac{\pi}{4} + m2\pi \\ x = \dfrac{5\pi}{4} + m2\pi \end{array}\right..$$

Thay $x = \dfrac{\pi}{4}$; $x = \dfrac{5\pi}{4}$ vào $y = \sqrt{2} - 2\sin x$, chỉ có $x = \dfrac{5\pi}{4}$ thì $y = \sqrt{2} - 2\sin x \ne 0$. Vậy PT có các nghiệm là $x = \dfrac{5\pi}{4} + m2\pi$ ($m \in \mathbb{Z}$).

---

**Thí dụ 7.** *Giải phương trình:* $\cos 3x \tan 5x = \sin 7x$.

*Lời giải.* ĐK: $\cos 5x \ne 0$. Hàm số $y = \cos 5x$ có chu kì $T = \dfrac{2\pi}{5}$. Khi đó:

$$\cos 3x \tan 5x = \sin 7x \Leftrightarrow 2\sin 5x \cos 3x = 2\sin 7x \cos 5x \Leftrightarrow \sin 8x = \sin 12x$$

$$\Leftrightarrow \left[\begin{array}{l} x = \dfrac{k\pi}{2} = \dfrac{5k}{4}\cdot \dfrac{2\pi}{5} \\ x = \dfrac{\pi}{20} + \dfrac{k\pi}{10} = \dfrac{\pi}{20} + \dfrac{k}{4}\cdot \dfrac{2\pi}{5} \end{array}\right.\ (k \in \mathbb{Z}) \Leftrightarrow \left[\begin{array}{l} x = \dfrac{5(4m + r)}{4}\cdot \dfrac{2\pi}{5} \\ x = \dfrac{\pi}{20} + \dfrac{4m + r}{4}\cdot \dfrac{2\pi}{5} \end{array}\right.\ (m \in \mathbb{Z}, r = 0; 1; 2; 3)$$

$$\Leftrightarrow \left[\begin{array}{l} x = \dfrac{r\pi}{2} + m2\pi \\ x = \dfrac{\pi}{20} + \dfrac{r\pi}{10} + \dfrac{m2\pi}{5} \end{array}\right..$$

- Thay $x = \dfrac{r\pi}{2}$ ($r = 0; 1; 2; 3$) vào $y = \cos 5x$, chỉ có $x = 0$; $x = \pi$ thì $y = \cos 5x \ne 0$. Do đó $x = m2\pi$; $x = \pi + m2\pi$ ($m \in \mathbb{Z}$) là các nghiệm của PT.
- Thay $x = \dfrac{\pi}{20} + \dfrac{r\pi}{10}$ ($r = 0; 1; 2; 3$) vào $y = \cos 5x$, ta thấy các giá trị đều làm cho $y = \cos 5x \ne 0$. Do đó $x = \dfrac{\pi}{20} + \dfrac{k\pi}{10}$ ($k \in \mathbb{Z}$) (viết gọn) là các nghiệm của PT.

Vậy PT đã cho có các nghiệm là: $x = m2\pi$; $x = \pi + m2\pi$ ($m \in \mathbb{Z}$) và $x = \dfrac{\pi}{20} + \dfrac{k\pi}{10}$ ($k \in \mathbb{Z}$).

---

**Thí dụ 8 (Đề thi tuyển sinh Đại học khối A, 2009).** *Giải phương trình:* $\dfrac{(1 - 2\sin x)\cos x}{(1 + 2\sin x)(1 - \sin x)} = \sqrt{3}$.

*Lời giải.* ĐK: $(1 + 2\sin x)(1 - \sin x) \ne 0 \Leftrightarrow 1 + \sin x - 2\sin^2 x \ne 0 \Leftrightarrow \cos 2x + \sin x \ne 0$.

Vì $y = \cos 2x$ có chu kì $T_1 = \pi$, $y = \sin x$ có chu kì $T_2 = 2\pi$ nên $y = \cos 2x + \sin x$ có chu kì $T = m_1 \pi = m_2 \cdot 2\pi$ ($m_1, m_2 \in \mathbb{N}^*$, $(m_1, m_2) = 1$) $\Rightarrow m_1 = 2, m_2 = 1 \Rightarrow T = 2\pi$. Khi đó:

$$\frac{(1 - 2\sin x)\cos x}{(1 + 2\sin x)(1 - \sin x)} = \sqrt{3} \Leftrightarrow \cos x - \sqrt{3}\sin x = \sin 2x + \sqrt{3}\cos 2x \Leftrightarrow \cos\!\left(x + \frac{\pi}{3}\right) = \cos\!\left(2x - \frac{\pi}{6}\right)$$

$$\Leftrightarrow \left[\begin{array}{l} x = \dfrac{\pi}{2} + k2\pi \\ x = -\dfrac{\pi}{18} + k\dfrac{2\pi}{3} = -\dfrac{\pi}{18} + \dfrac{k}{3}\cdot 2\pi \end{array}\right.\ (k \in \mathbb{Z}) \Leftrightarrow \left[\begin{array}{l} x = \dfrac{\pi}{2} + k2\pi \\ x = -\dfrac{\pi}{18} + m2\pi \\ x = \dfrac{11\pi}{18} + m2\pi \\ x = \dfrac{23\pi}{18} + m2\pi \end{array}\right.\ (k, m \in \mathbb{Z}).$$

Thay $x = \dfrac{\pi}{2}$; $x = -\dfrac{\pi}{18}$; $x = \dfrac{11\pi}{18}$; $x = \dfrac{23\pi}{18}$ vào $y = \cos 2x + \sin x$ thì chỉ có $x = -\dfrac{\pi}{18}$; $x = \dfrac{11\pi}{18}$; $x = \dfrac{23\pi}{18}$ làm $y = \cos 2x + \sin x \ne 0$. Do đó, nghiệm của PT đã cho là $x = -\dfrac{\pi}{18} + k\dfrac{2\pi}{3}$ ($k \in \mathbb{Z}$).

---

**Thí dụ 9.** *Giải phương trình:* $\dfrac{\sin x + \sin 2x + \sin 3x}{\cos x + \cos 2x + \cos 3x} = \sqrt{3}$.

*Lời giải.* ĐK: $\cos x + \cos 2x + \cos 3x \ne 0$.

Vì $y = \cos x$ có chu kì $T_1 = 2\pi$, $y = \cos 2x$ có chu kì $T_2 = \pi$, $y = \cos 3x$ có chu kì $T_3 = \dfrac{2\pi}{3}$ nên $y = \cos x + \cos 2x + \cos 3x$ có chu kì $T = 2\pi$. Khi đó:

$$\frac{2\sin 2x \cos x + \sin 2x}{2\cos 2x \cos x + \cos 2x} = \sqrt{3} \Leftrightarrow \frac{\sin 2x(2\cos x + 1)}{\cos 2x(2\cos x + 1)} = \sqrt{3} \Leftrightarrow \tan 2x = \sqrt{3}$$

$$\Leftrightarrow x = \frac{\pi}{6} + \frac{k\pi}{2} = \frac{\pi}{6} + \frac{k}{4}\cdot 2\pi\ (k \in \mathbb{Z}) \Leftrightarrow x = \frac{\pi}{6} + \frac{r\pi}{2} + m2\pi\ (r = 0; 1; 2; 3)$$

$$\Leftrightarrow \left[\begin{array}{l} x = \dfrac{\pi}{6} + m2\pi \\ x = \dfrac{2\pi}{3} + m2\pi \\ x = \dfrac{7\pi}{6} + m2\pi \\ x = \dfrac{5\pi}{3} + m2\pi \end{array}\right.\ (m \in \mathbb{Z}).$$

Thay $x = \dfrac{\pi}{6}$; $x = \dfrac{2\pi}{3}$; $x = \dfrac{7\pi}{6}$; $x = \dfrac{5\pi}{3}$ vào $y = \cos x + \cos 2x + \cos 3x$, chỉ có $x = \dfrac{\pi}{6}$; $x = \dfrac{7\pi}{6}$; $x = \dfrac{5\pi}{3}$ thì $y \ne 0$.

Vậy các nghiệm của PT là: $x = \dfrac{\pi}{6} + m2\pi$; $x = \dfrac{7\pi}{6} + m2\pi$; $x = \dfrac{5\pi}{3} + m2\pi$ ($m \in \mathbb{Z}$).

---

**Thí dụ 10.** *Giải phương trình:* $\dfrac{1}{\tan x + \cot 2x} = \dfrac{\sqrt{2}(\sin x - \cos x)}{\cot x - 1}$.

*Lời giải.* ĐK: $\sin x \cos x (\tan x + \cot 2x)(\cot x - 1) \ne 0$.

Xét hàm số $y = f(x) = \sin x \cos x (\tan x + \cot 2x)(\cot x - 1)$. Với $T = 2\pi$ ta có:

$$f(x + T) = \sin(x + 2\pi)\cos(x + 2\pi)[\tan(x + 2\pi) + \cot(2x + 4\pi)][\cot(x + 2\pi) - 1] = f(x).$$

Khi đó:

$$\frac{1}{\tan x + \cot 2x} = \frac{\sqrt{2}(\sin x - \cos x)}{\cot x - 1} \Leftrightarrow \frac{\sin 2x}{2\sin^2 x + \cos 2x} = -\sqrt{2}\sin x$$

$$\Leftrightarrow \sin 2x = -\sqrt{2}\sin x \Leftrightarrow \sin x(2\cos x + \sqrt{2}) = 0 \Leftrightarrow \left[\begin{array}{l} \sin x = 0 \\ \cos x = -\dfrac{\sqrt{2} }{2} \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = k\pi \\ x = \dfrac{3\pi}{4} + k2\pi \\ x = -\dfrac{3\pi}{4} + k2\pi \end{array}\right.\ (k \in \mathbb{Z}).$$

Thay $x = 0$; $x = \dfrac{3\pi}{4}$; $x = -\dfrac{3\pi}{4}$ vào $f(x) = \sin x \cos x (\tan x + \cot 2x)(\cot x - 1)$ chỉ có $x = \dfrac{3\pi}{4}$ thì $f(x) \ne 0$. Vậy PT có các nghiệm là $x = \dfrac{3\pi}{4} + k2\pi$ ($k \in \mathbb{Z}$).

*Nhận xét.* Hàm số $y = f(x) = \sin x \cos x (\tan x + \cot 2x)(\cot x - 1)$ khá phức tạp nên việc tìm chu kì là tương đối khó với nhiều học sinh. Như vậy ta có thể không tìm chu kì mà tìm số $T$ thỏa mãn $f(x + T) = f(x)$ và dễ dàng tìm được $T = 2\pi$ (chu kì cơ sở của hàm số này là $\pi$).

## 3. Bài tập rèn luyện

*Giải các phương trình sau:*

1. $2\tan x + \cot 2x = 2\sin 2x + \dfrac{1}{2\sin 2x}$.
2. $\dfrac{3(\sin x + \tan x)}{\tan x - \sin x} - 2\cos x = 2$.
3. $2\sin x + \cot x = 2\sin 2x + 1$.
4. $\tan^4 x + 1 = \dfrac{(2 - \sin^2 2x)\sin 3x}{\cos^4 x}$.
5. $\dfrac{\cos^2 x(\cos x - 1)}{\sin x + \cos x} = 2(1 + \sin x)$.
6. $\cot x - \tan x + 4\sin 2x = \dfrac{2}{\sin 2x}$.
7. $\dfrac{\tan^2 x + \tan x}{\tan^2 x + 1} = \dfrac{\sqrt{2} }{2}\sin\!\left(x + \dfrac{\pi}{4}\right)$.
8. $\dfrac{(1 - 2\sin x)\cos x}{(1 + 2\sin x)(1 - \sin x)} = \sqrt{3}$.
9. $5\sin x - 2 = 3(1 - \sin x)\tan^2 x$.
10. $\tan\!\left(\dfrac{\pi}{4} - x\right) = 5\sin^2 x + 1$.
