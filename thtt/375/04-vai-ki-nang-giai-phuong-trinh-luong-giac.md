---
layout: thtt_article
title: "Vài kĩ năng giải phương trình lượng giác"
slug: "04-vai-ki-nang-giai-phuong-trinh-luong-giac"
section: "Chuẩn bị thi vào Đại học"
author: "Nguyễn Minh Nhiên (GV THPT Quế Võ số 1, Bắc Ninh)"
issue: 375
month: "09"
year: 2008
magazine_pages: "7–8, 29"
pages: "7–8, 29"
lang: vi
permalink: /thtt/375/04-vai-ki-nang-giai-phuong-trinh-luong-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/photos/muc-dai-hoc.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Trong các đề thi tuyển sinh vào Đại học, Cao đẳng những năm gần đây, đa số các bài toán về giải phương trình lượng giác đều rơi vào một trong hai dạng: *Phương trình đưa về dạng tích* hoặc *phương trình chứa ẩn ở mẫu*. Nhằm giúp các bạn ôn thi có kết quả tốt, chúng tôi xin giới thiệu một số kĩ năng quan trọng để giải các dạng toán đó.

## I. Phương trình đưa về dạng tích

### 1) Sử dụng các công thức biến đổi lượng giác: công thức biến đổi tích thành tổng, tổng thành tích, công thức hạ bậc,...

**Thí dụ 1.** *Giải phương trình*

$$\sin x + \sin 2x + \sin 3x + \sin 4x + \sin 5x + \sin 6x = 0. \qquad (1)$$

**Lời giải.**

$$\text{PT } (1) \Leftrightarrow (\sin 6x + \sin x) + (\sin 5x + \sin 2x) + (\sin 4x + \sin 3x) = 0$$

$$\Leftrightarrow 2\sin\frac{7x}{2}\left(\left(\cos\frac{5x}{2} + \cos\frac{x}{2}\right) + \cos\frac{3x}{2}\right) = 0$$

$$\Leftrightarrow 2\sin\frac{7x}{2}\cos\frac{3x}{2}(2\cos x + 1) = 0.$$

Giải các phương trình $\sin\dfrac{7x}{2} = 0$, $\cos\dfrac{3x}{2} = 0$, $2\cos x + 1 = 0$, ta được các họ nghiệm của PT $(1)$ là

$$x = \frac{2k\pi}{7}; \quad x = \frac{\pi}{3} + \frac{2k\pi}{3}; \quad x = \pm\frac{2\pi}{3} + 2k\pi \quad (k \in \mathbb{Z}).$$

*Lưu ý.* Khi nhóm các số hạng chứa sin (hoặc côsin) của các góc với nhau, cần để ý đến những góc sao cho tổng hoặc hiệu các góc đó bằng nhau để làm xuất hiện nhân tử chung.

---

**Thí dụ 2.** *Giải phương trình*

$$\cos 3x\cos^3 x - \sin 3x\sin^3 x = \frac{2 + 3\sqrt{2}}{8}. \qquad (2)$$

**Lời giải.** PT $(2)$ tương đương với

$$\frac{1}{2}\cos^2 x(\cos 4x + \cos 2x) - \frac{1}{2}\sin^2 x(\cos 2x - \cos 4x) = \frac{2 + 3\sqrt{2}}{8}$$

$$\Leftrightarrow \cos 4x(\cos^2 x + \sin^2 x) + \cos 2x(\cos^2 x - \sin^2 x) = \frac{2 + 3\sqrt{2}}{4}$$

$$\Leftrightarrow \cos 4x + \cos^2 2x = \frac{2 + 3\sqrt{2}}{4} \Leftrightarrow 4\cos 4x + 2(1 + \cos 4x) = 2 + 3\sqrt{2}$$

$$\Leftrightarrow \cos 4x = \frac{\sqrt{2}}{2} \Leftrightarrow x = \pm\frac{\pi}{16} + \frac{k\pi}{2} \quad (k \in \mathbb{Z}).$$

*Lưu ý.* Việc khéo léo sử dụng công thức biến đổi tích thành tổng có thể giúp ta tránh được việc sử dụng công thức lượng giác góc nhân ba.

---

**Thí dụ 3.** *Giải phương trình*

$$2\cos^2\left(\frac{\pi}{4} - 2x\right) + \sqrt{3}\cos 4x = 4\cos^2 x - 1. \qquad (3)$$

**Lời giải.**

$$\text{PT } (3) \Leftrightarrow 1 + \cos\left(\frac{\pi}{2} - 4x\right) + \sqrt{3}\cos 4x = 4\cos^2 x - 1$$

$$\Leftrightarrow \sin 4x + \sqrt{3}\cos 4x = 2(2\cos^2 x - 1) \Leftrightarrow \frac{1}{2}\sin 4x + \frac{\sqrt{3}}{2}\cos 4x = \cos 2x$$

$$\Leftrightarrow \cos\left(4x - \frac{\pi}{6}\right) = \cos 2x.$$

Phương trình có các họ nghiệm

$$x = \frac{\pi}{12} + k\pi; \quad x = \frac{\pi}{36} + \frac{k\pi}{3} \quad (k \in \mathbb{Z}).$$

### 2) Sử dụng một số biến đổi khác

Để đưa phương trình về dạng tích điều quan trọng nhất vẫn là làm sao để phát hiện ra nhân tử chung nhanh nhất. Sau đây là một số công thức biến đổi hữu ích:

- $\sin^2 x = (1 - \cos x)(1 + \cos x)$; $\quad \cos^2 x = (1 - \sin x)(1 + \sin x)$; $\quad \cos 2x = (\cos x - \sin x)(\cos x + \sin x)$.
- $1 + \sin 2x = (\sin x + \cos x)^2$; $\quad 1 - \sin 2x = (\sin x - \cos x)^2$.
- $1 + \tan x = \dfrac{\sin x + \cos x}{\cos x}$; $\quad \sqrt{2}\sin\left(x + \dfrac{\pi}{4}\right) = \sin x + \cos x$.
- $1 + \cos 2x + \sin 2x = 2\cos x(\sin x + \cos x)$; $\quad 1 - \cos 2x + \sin 2x = 2\sin x(\sin x + \cos x)$.

**Thí dụ 4.** *Giải phương trình*

$$2\sin x(1 + \cos 2x) + \sin 2x = 1 + 2\cos x. \qquad (4)$$

**Lời giải.**

$$\text{PT } (4) \Leftrightarrow 2\sin x \cdot 2\cos^2 x + 2\sin x\cos x = 1 + 2\cos x \Leftrightarrow (2\cos x + 1)(2\sin x\cos x - 1) = 0.$$

Phần còn lại dành cho bạn đọc.

**Thí dụ 5.** *Giải phương trình*

$$\cos 2x + 3\sin 2x + 5\sin x - 3\cos x = 3. \qquad (5)$$

**Lời giải.** PT $(5)$ tương đương với

$$(6\sin x\cos x - 3\cos x) - (2\sin^2 x - 5\sin x + 2) = 0$$

$$\Leftrightarrow 3\cos x(2\sin x - 1) - (2\sin x - 1)(\sin x - 2) = 0 \Leftrightarrow (2\sin x - 1)(3\cos x - \sin x + 2) = 0.$$

Phương trình này tương đương với hai phương trình cơ bản (xin dành cho bạn đọc giải tiếp).

## II. Phương trình chứa ẩn ở mẫu

Với loại phương trình này khi giải nếu không cẩn thận rất dễ dẫn đến lấy thừa hoặc thiếu nghiệm. Điều quan trọng đầu tiên là đặt điều kiện và kiểm tra điều kiện xác định (thường dùng đường tròn lượng giác để loại nghiệm). Ngoài ra, với các phương trình chứa $\tan, \cot$, có thể sử dụng các công thức sau (lưu ý điều kiện xác định):

- $\tan a \pm \tan b = \dfrac{\sin(a \pm b)}{\cos a \cos b}$; $\quad \cot a \pm \cot b = \dfrac{\sin(b \pm a)}{\sin a \sin b}$ (lưu ý: trong bài in có mẫu $\cos a \cos b$, đúng là $\sin a \sin b$).
- $\tan a + \cot b = \dfrac{\cos(a - b)}{\cos a \sin b}$; $\quad \tan a - \cot b = \dfrac{-\cos(a + b)}{\cos a \sin b}$.
- $\tan a + \cot a = \dfrac{2}{\sin 2a}$; $\quad \cot a - \tan a = 2\cot 2a$.
- $1 + \tan a \tan b = \dfrac{\cos(a - b)}{\cos a \cos b}$; $\quad 1 - \tan a \tan b = \dfrac{\cos(a + b)}{\cos a \cos b}$.

**Thí dụ 6.** *Giải phương trình*

$$\cot x = \tan x + \frac{2\cos 4x}{\sin 2x}. \qquad (6)$$

**Lời giải.** Điều kiện: $\sin 2x \ne 0 \Leftrightarrow x \ne \dfrac{k\pi}{2}$ ($k \in \mathbb{Z}$).

$$\text{PT } (6) \Leftrightarrow \cot x - \tan x = \frac{2\cos 4x}{\sin 2x} \Leftrightarrow \frac{2\cos 2x}{\sin 2x} = \frac{2\cos 4x}{\sin 2x}$$

$$\Leftrightarrow \cos 4x = \cos 2x \Leftrightarrow x = m\pi \text{ hoặc } x = \frac{m\pi}{3} \quad (m \in \mathbb{Z}).$$

Đối chiếu điều kiện ta được nghiệm $x = \pm\dfrac{\pi}{3} + m\pi$ ($m \in \mathbb{Z}$).

---

**Thí dụ 7.** *Giải phương trình*

$$\frac{4\cos^3 x + 2\cos^2 x(2\sin x - 1) - \sin 2x - 2(\sin x + \cos x)}{2\sin^2 x - 1} = 0. \qquad (7)$$

**Lời giải.** Điều kiện: $2\sin^2 x - 1 \ne 0 \Leftrightarrow \cos 2x \ne 0$ hay $x \ne \dfrac{\pi}{4} + \dfrac{k\pi}{2}$ ($k \in \mathbb{Z}$).

$$\text{PT } (7) \Leftrightarrow 4\cos^2 x(\sin x + \cos x) - 2\cos x(\sin x + \cos x) - 2(\sin x + \cos x) = 0$$

$$\Leftrightarrow 2(\sin x + \cos x)(\cos x - 1)(2\cos x + 1) = 0.$$

Từ đó tìm được $x = -\dfrac{\pi}{4} + m\pi$, hoặc $x = 2m\pi$, hoặc $x = \pm\dfrac{2\pi}{3} + 2m\pi$ ($m \in \mathbb{Z}$). Đối chiếu điều kiện ta được nghiệm

$$x = \frac{2m\pi}{3} \quad (m \in \mathbb{Z}).$$

---

**Thí dụ 8.** *Giải phương trình*

$$3\tan 3x + \cot 2x = 2\tan x + \frac{2}{\sin 4x}. \qquad (8)$$

**Lời giải.** Điều kiện: $\cos 3x \ne 0, \sin 2x \ne 0, \cos x \ne 0, \sin 4x \ne 0$, hay $x \ne \dfrac{\pi}{6} + \dfrac{k\pi}{3}$ và $x \ne \dfrac{k\pi}{4}$ ($k \in \mathbb{Z}$) $(*)$.

$$\text{PT } (8) \Leftrightarrow 2(\tan 3x - \tan x) + (\tan 3x + \cot 2x) = \frac{2}{\sin 4x}$$

$$\Leftrightarrow \frac{2\sin 2x}{\cos 3x\cos x} + \frac{\cos x}{\cos 3x\sin 2x} = \frac{2}{\sin 4x}$$

$$\Leftrightarrow 4\sin 4x\sin x + 2\cos 2x\cos x = 2\cos 3x$$

$$\Leftrightarrow 4\sin 4x\sin x + \cos 3x + \cos x = 2\cos 3x$$

$$\Leftrightarrow 4\sin 4x\sin x = \cos 3x - \cos x$$

$$\Leftrightarrow 8\sin 2x\cos 2x\sin x = -2\sin 2x\sin x.$$

Do điều kiện $(*)$ suy ra $\cos 2x = -\dfrac{1}{4}$. Bạn đọc tiếp tục hoàn thành nốt bài giải.

## Bài tập tự luyện

Giải các phương trình:
1. $\cos 3x + \cos 2x - \cos x - 1 = 0$;
2. $(1 - \tan x)(1 + \sin 2x) = 1 + \tan x$;
3. $\sin 2x + \sin x - \dfrac{1}{\sin 2x} - \dfrac{1}{2\sin x} = 2\cot 2x$;
4. $\dfrac{1}{\tan x + \cot 2x} = \dfrac{\sqrt{2}(\cos x - \sin x)}{\cot x - 1}$;
5. $\cos x\cos 2x\cos 3x + \sin x\sin 2x\sin 3x = \dfrac{1}{2}$;
6. $\sin^3 x - \cos^3 x = \cos 2x\tan\left(x + \dfrac{\pi}{4}\right)\tan\left(x - \dfrac{\pi}{4}\right)$;
7. $\sin x\cos 4x - \sin^2 2x = 4\sin^2\left(\dfrac{\pi}{4} - \dfrac{x}{2}\right) - \dfrac{7}{2}$.
