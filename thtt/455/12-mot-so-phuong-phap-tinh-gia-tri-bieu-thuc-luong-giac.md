---
layout: thtt_article
title: "Một số phương pháp tính giá trị biểu thức lượng giác"
slug: "12-mot-so-phuong-phap-tinh-gia-tri-bieu-thuc-luong-giac"
section: "Diễn đàn dạy học toán"
author: "Đặng Thanh Hải – Phạm Thị Phương Thúy (GV Học viện PK–KQ, Sơn Tây, Hà Nội)"
issue: 455
month: "05"
year: 2015
magazine_pages: "29–30"
pages: "29–30"
lang: vi
permalink: /thtt/455/12-mot-so-phuong-phap-tinh-gia-tri-bieu-thuc-luong-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/photos/header-diendan-dht.webp' | relative_url }}" alt="Diễn đàn dạy học toán">
</figure>

Bài viết trình bày một số phương pháp cơ bản để tính giá trị các biểu thức lượng giác mà không dùng bảng số hay máy tính.

## Phương pháp 1: Biến đổi lượng giác đưa về các góc đặc biệt

**Bài toán 1** *(ĐHQG Hà Nội năm 2001, khối A).* Tính $P = \cos 12^\circ + \cos 18^\circ - 4\cos 15^\circ \cos 21^\circ \cos 24^\circ$.

*Lời giải.*
$$\begin{aligned}
P &= 2\cos 15^\circ \cos 3^\circ - 4\cos 15^\circ \cos 21^\circ \cos 24^\circ \\
  &= 2\cos 15^\circ[\cos 3^\circ - 2\cos 21^\circ \cos 24^\circ] \\
  &= 2\cos 15^\circ[\cos 3^\circ - \cos 45^\circ - \cos 3^\circ] \\
  &= -2\cos 15^\circ \cos 45^\circ = -(\cos 60^\circ + \cos 30^\circ) = -\frac{1 + \sqrt{3}}{2}. \;\blacksquare
\end{aligned}$$

**Bài toán 2.** Tính $P = \sin 10^\circ \sin 20^\circ \cdots \sin 80^\circ$.

*Lời giải.* Từ công thức góc nhân ba:

$$\sin 3x = 3\sin x - 4\sin^3 x = 4\sin x\left(\frac{3}{4}\cos^2 x - \frac{1}{4}\sin^2 x\right) = 4\sin x \sin(60^\circ - x)\sin(60^\circ + x). \tag{1}$$

Áp dụng (1) cho $x = 10^\circ$ và $x = 20^\circ$:
$\sin 30^\circ = 4\sin 10^\circ \sin 50^\circ \sin 70^\circ$ và $\sin 60^\circ = 4\sin 20^\circ \sin 40^\circ \sin 80^\circ$.

Từ đó $P = \dfrac{1}{16}[\sin 30^\circ \cdot \sin 60^\circ]^2 = \dfrac{3}{256}$. $\blacksquare$

## Phương pháp 2: Dùng các phép biến đổi tương đương

**Bài toán 3** *(ĐH Cảnh sát PCCC năm 2001, khối A).* Tính $P = 4\sin 18^\circ \sin 54^\circ$.

*Lời giải.* $P\cos 18^\circ = 4\sin 18^\circ \cos 18^\circ \sin 54^\circ = 2\sin 36^\circ \cos 36^\circ = \sin 72^\circ = \cos 18^\circ \Rightarrow P = 1$. $\blacksquare$

**Bài toán 4** *(ĐH An ninh năm 2001, khối A).* Tính $P = \sin^2 50^\circ + \sin^2 70^\circ - \cos 50^\circ \cos 70^\circ$.

*Lời giải.*
$$P = \frac{1 - \cos 100^\circ}{2} + \frac{1 - \cos 140^\circ}{2} - \cos 50^\circ \cos 70^\circ = 1 - \cos 120^\circ \cos 20^\circ - \frac{1}{2}[\cos 120^\circ + \cos 20^\circ] = 1 + \frac{1}{2}\cos 20^\circ - \frac{1}{2}\left(-\frac{1}{2} + \cos 20^\circ\right) = \frac{5}{4}. \;\blacksquare$$

**Bài toán 5.** Tính $S = \tan\dfrac{3\pi}{11} + 4\sin\dfrac{2\pi}{11}$.

*Lời giải.* Đặt $\alpha = \dfrac{\pi}{11}$. Ta có:

$$S^2 = \left(\frac{\sin 3\alpha}{\cos 3\alpha} + 4\sin 2\alpha\right)^2 = \frac{1}{\cos^2 3\alpha}\left[\sin^2 3\alpha + 16\cos^2 3\alpha \sin^2 2\alpha + 8\sin 3\alpha \cos 3\alpha \sin 2\alpha\right]. \tag{1}$$

Rút gọn biểu thức trong ngoặc vuông:

$$\begin{aligned}
&\sin^2 3\alpha + 16\cos^2 3\alpha(1 - \cos^2 2\alpha) + 4\sin 6\alpha \sin 2\alpha \\
&= 11\cos^2 3\alpha + 1 + 4\cos^2 3\alpha - 16\cos^2 3\alpha \cos^2 2\alpha + 2(\cos 4\alpha - \cos 8\alpha) \\
&= 11\cos^2 3\alpha - 1 - 2(\cos 2\alpha + \cos 4\alpha + \cos 6\alpha + \cos 8\alpha + \cos 10\alpha) \\
&= 11\cos^2 3\alpha - 1 - \frac{1}{\sin\alpha}(\sin 11\alpha - \sin\alpha) = 11\cos^2 3\alpha \quad (\text{do } \sin 11\alpha = \sin\pi = 0).
\end{aligned}$$

Thế vào (1) suy ra $S^2 = 11$. Vì $S > 0$ nên $S = \sqrt{11}$. $\blacksquare$

## Phương pháp 3: Tìm phương trình đại số nhận biểu thức lượng giác làm nghiệm

**Bài toán 6.** Tính $\sin 18^\circ$.

*Lời giải.* Đặt $t = \sin 18^\circ \in (0; 1)$. Từ $\sin 54^\circ = \cos 36^\circ$ suy ra $3t - 4t^3 = 1 - 2t^2 \Leftrightarrow (t - 1)(4t^2 + 2t - 1) = 0 \Leftrightarrow t = \dfrac{\sqrt{5} - 1}{4}$. Vậy $\sin 18^\circ = \dfrac{\sqrt{5} - 1}{4}$. $\blacksquare$

**Bài toán 7.** Tính $S = \tan^4 10^\circ + \tan^4 50^\circ + \tan^4 70^\circ$.

*Lời giải.* Nhận xét $\tan^2 30^\circ = \tan^2 150^\circ = \tan^2 210^\circ = \dfrac{1}{3}$, nên $x = 10^\circ, 50^\circ, 70^\circ$ là nghiệm của phương trình $\tan^2 3x = \dfrac{1}{3}$ (1). Khai triển $\tan 3x = \dfrac{3\tan x - \tan^3 x}{1 - 3\tan^2 x}$ và đặt $t = \tan^2 x$, phương trình (1) trở thành:

$$3t^3 - 27t^2 + 33t - 1 = 0. \tag{2}$$

Suy ra $t_1 = \tan^2 10^\circ, t_2 = \tan^2 50^\circ, t_3 = \tan^2 70^\circ$ là ba nghiệm của (2). Theo định lí Viète, $t_1 + t_2 + t_3 = 9$ và $t_1 t_2 + t_2 t_3 + t_3 t_1 = 11$, do đó:

$$S = t_1^2 + t_2^2 + t_3^2 = (t_1 + t_2 + t_3)^2 - 2(t_1 t_2 + t_2 t_3 + t_3 t_1) = 9^2 - 2\cdot 11 = 59. \;\blacksquare$$

## Bài tập luyện tập

1. Tính $S = \dfrac{1}{\cos^2\frac{\pi}{7}} + \dfrac{1}{\cos^2\frac{3\pi}{7}} + \dfrac{1}{\cos^2\frac{5\pi}{7}}$.
2. Tính $S = \tan 1^\circ(2\sin 2^\circ + 4\sin 4^\circ + \dots + 178\sin 178^\circ)$.
3. Tính $S = \dfrac{1}{\cos 20^\circ}(\tan 30^\circ + \tan 40^\circ + \tan 50^\circ + \tan 60^\circ)$.
