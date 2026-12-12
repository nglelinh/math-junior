---
layout: thtt_article
title: "Giải đáp «Một bài toán hai đáp án» & «Chỉ có 3 tiếp tuyến chung!»"
slug: "12-sai-lam-o-dau-chi-co-3-tiep-tuyen-chung"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Văn Xá (GV THPT Yên Phong Số 2, Bắc Ninh)"
issue: 461
month: "11"
year: 2015
magazine_pages: "39"
pages: "39"
lang: vi
permalink: /thtt/461/12-sai-lam-o-dau-chi-co-3-tiep-tuyen-chung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/461/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

## Giải đáp: Một bài toán hai đáp án

*(Đề đăng trên TH&amp;TT số 457, tháng 7 năm 2015)*

*KIHIVI*

Cách giải của bạn *Nam* sai, bạn *Bình* đúng.

Bạn *Nam* sai ở chỗ: Số cách chia $8$ đội thành $2$ bảng là $C_2^1 \cdot C_8^4$. Khi bạn *Nam* chọn $C_2^1 \cdot C_8^4$ cách, có nghĩa là bạn đã chọn trùng lặp các trường hợp vì khi lấy $C_8^4$ cách có nghĩa đã chọn tất cả các trường hợp phân biệt cần sắp xếp vào hai bảng $A, B$. Ví dụ: khi chọn $C_8^4$ thì có trường hợp bảng $A$ có $4$ đội $a, b, c, d$; bảng $B$ có $4$ đội $e, f, g, h$ và cũng đã có trường hợp bảng $A$ có $4$ đội $e, f, g, h$; bảng $B$ có $4$ đội $a, b, c, d$. Như vậy không cần nhân thêm $C_2^1$.

*Nhận xét:* Tuyên dương hai bạn sau đã phát hiện đúng sai lầm: Triệu Ninh Ngân (10A9, THPT Dương Quảng Hàm, Văn Giang, Hưng Yên) và Hồ Thanh Tùng (12C1, THPT Kim Liên, Nam Đàn, Nghệ An).

## Chỉ có 3 tiếp tuyến chung!

*Nguyễn Văn Xá (GV THPT Yên Phong Số 2, Bắc Ninh)*

Trong buổi ôn tập về đường tròn, Hình học lớp 10, thầy giáo ra bài toán: *"Viết PT tiếp tuyến chung của hai đường tròn $(C_1): x^2 + y^2 - 4x - 5 = 0$, $(C_2): x^2 + y^2 + 8x - 6y + 16 = 0$."*

Lời giải của bạn *Yên* và bạn *Phong* như sau:

**Lời giải của Yên.** $(C_1)$ có tâm $I_1(2; 0)$ bán kính $R_1 = 3$; $(C_2)$ tâm $I_2(-4; 3)$, bán kính là $R_2 = 3$. Gọi tiếp tuyến chung của $(C_1), (C_2)$ là $\Delta: ax + by + c = 0$, $a^2 + b^2 \ne 0$. Khi đó

$$\begin{cases} d(I_1, \Delta) = R_1 \\ d(I_2, \Delta) = R_2 \end{cases} \Leftrightarrow \begin{cases} \dfrac{|2a + c|}{\sqrt{a^2 + b^2}} = 3 \\ \dfrac{|-4a + 3b + c|}{\sqrt{a^2 + b^2}} = 3 \end{cases} \Leftrightarrow \begin{cases} 4a^2 + 4ac + c^2 = 9a^2 + 9b^2 \\ |-4a + 3b + c| = |2a + c|. \end{cases}$$

- **TH1:** $\begin{cases} 4a^2 + 4ac + c^2 = 9a^2 + 9b^2 \\ -4a + 3b + c = 2a + c \end{cases} \Leftrightarrow \begin{cases} 41a^2 - 4ac - c^2 = 0 \\ b = 2a. \end{cases}$
  Chọn $b = 2$ thì $a = 1$ và $c^2 + 4c - 41 = 0 \Leftrightarrow c = -2 \pm 3\sqrt{5}$. Ta được hai tiếp tuyến chung là $x + 2y - 2 \pm 3\sqrt{5} = 0$.
- **TH2:** $\begin{cases} 4a^2 + 4ac + c^2 = 9a^2 + 9b^2 \\ -4a + 3b + c = -2a - c \end{cases} \Leftrightarrow \begin{cases} 4ac + c^2 = 5a^2 + 9b^2 \\ 3b = 2a - 2c. \end{cases}$
  Chọn $b = 4$ thì $\begin{cases} 4ac + c^2 = 5a^2 + 144 \\ a = 6 + c \end{cases} \Leftrightarrow \begin{cases} 4(6 + c)c + c^2 = 5(6 + c)^2 + 144 \\ a = 6 + c \end{cases} \Leftrightarrow \begin{cases} 36c + 324 = 0 \\ a = 6 + c \end{cases} \Leftrightarrow \begin{cases} c = -9 \\ a = -3. \end{cases}$
  Ta được tiếp tuyến chung $-3x + 4y - 9 = 0 \Leftrightarrow 3x - 4y + 9 = 0$.

Vậy có $3$ tiếp tuyến chung giữa $(C_1)$ và $(C_2)$ là $x + 2y - 2 \pm 3\sqrt{5} = 0,\; 3x - 4y + 9 = 0$.

**Lời giải của Phong.** $(C_1)$ có tâm $I_1(2; 0)$ bán kính $R_1 = 3$; $(C_2)$ tâm $I_2(-4; 3)$, bán kính là $R_2 = 3$. Gọi tiếp tuyến chung của $(C_1), (C_2)$ là $\Delta: y = kx + m \Leftrightarrow kx - y + m = 0$. Khi đó

$$\begin{cases} d(I_1, \Delta) = R_1 \\ d(I_2, \Delta) = R_2 \end{cases} \Leftrightarrow \begin{cases} \dfrac{|2k + m|}{\sqrt{k^2 + 1}} = 3 \\ \dfrac{|-4k - 3 + m|}{\sqrt{k^2 + 1}} = 3 \end{cases} \Leftrightarrow \begin{cases} 4k^2 + 4km + m^2 = 9k^2 + 9 \\ |2k + m| = |-4k - 3 + m|. \end{cases}$$

- **TH1:** $\begin{cases} 4k^2 + 4km + m^2 = 9k^2 + 9 \\ 2k + m = -4k - 3 + m \end{cases} \Leftrightarrow \begin{cases} 4m^2 - 8m - 41 = 0 \\ k = -\dfrac{1}{2} \end{cases} \Leftrightarrow \begin{cases} m = \dfrac{2 \pm 3\sqrt{5}}{2} \\ k = -\dfrac{1}{2}. \end{cases}$
  Ta được hai tiếp tuyến chung là $y = -\dfrac{1}{2}x + \dfrac{2 \pm 3\sqrt{5}}{2} \Leftrightarrow x + 2y - 2 \pm 3\sqrt{5} = 0$.
- **TH2:** $\begin{cases} 4k^2 + 4km + m^2 = 9k^2 + 9 \\ 2k + m = 4k + 3 - m \end{cases} \Leftrightarrow \begin{cases} 36k - 27 = 0 \\ 2m = 2k + 3 \end{cases} \Leftrightarrow \begin{cases} m = \dfrac{9}{4} \\ k = \dfrac{3}{4}. \end{cases}$
  Ta được tiếp tuyến chung là $y = \dfrac{3}{4}x + \dfrac{9}{4} \Leftrightarrow 3x - 4y + 9 = 0$.

Vậy có $3$ tiếp tuyến chung giữa $(C_1)$ và $(C_2)$ là $x + 2y - 2 \pm 3\sqrt{5} = 0,\; 3x - 4y + 9 = 0$.

Bạn *Yên* và bạn *Phong* rất tin tưởng vào kết quả của mình, vì thấy đáp số giống nhau. **Bạn có đồng ý với các kết quả này không?**
