---
layout: thtt_article
title: "Giải đáp «Chỉ có ba tiếp tuyến chung» (Số 461) & Bài toán \"rời rạc\""
slug: 14-sai-lam-o-dau-bai-toan-roi-rac
section: "Sai lầm ở đâu?"
author: "Kihivi, Phạm Quang Hùng (GV THPT chuyên Thái Bình)"
issue: 465
month: "03"
year: 2016
magazine_pages: "39"
pages: [41]
lang: vi
permalink: /thtt/465/14-sai-lam-o-dau-bai-toan-roi-rac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/465/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## GIẢI ĐÁP: CHỈ CÓ 3 TIẾP TUYẾN CHUNG

*(Đề đăng trên TH&TT số 461, tháng 11 năm 2015)*

**Phân tích.** $I_1 I_2 = 3\sqrt{5} > R_1 + R_2 = 6$ nên $(C_1)$ và $(C_2)$ ở ngoài nhau, do đó chúng phải có $4$ tiếp tuyến chung. Sai lầm ở lời giải của bạn *Yên* là ở TH2 đã chọn ngay $b = 4$ mà chưa biết $b$ có khác $0$ hay không. Sai lầm ở lời giải của bạn *Phong* là mới xét trường hợp tiếp tuyến có hệ số góc, mà chưa xét trường hợp tiếp tuyến không có hệ số góc (tiếp tuyến vuông góc với trục hoành). Có rất nhiều cách giải quyết bài toán này, sau đây là hai cách được cải tiến từ lời giải của bạn *Yên* và bạn *Phong*.

**Lời giải đúng 1.** $(C_1)$ có tâm $I_1(2; 0)$ bán kính $R_1 = 3$; $(C_2)$ tâm $I_2(-4; 3)$ bán kính $R_2 = 3$. Gọi tiếp tuyến chung của $(C_1)$ và $(C_2)$ là $\Delta : ax + by + c = 0$, $a^2 + b^2 \ne 0$. Khi đó

$$\begin{cases} d(I_1, \Delta) = R_1 \\ d(I_2, \Delta) = R_2 \end{cases} \Leftrightarrow \begin{cases} 4a^2 + 4ac + c^2 = 9a^2 + 9b^2 \\ |-4a + 3b + c| = |2a + c|. \end{cases}$$

- **TH1:** $\begin{cases} 4a^2 + 4ac + c^2 = 9a^2 + 9b^2 \\ -4a + 3b + c = 2a + c \end{cases} \Leftrightarrow \begin{cases} 41a^2 - 4ac - c^2 = 0 \\ b = 2a. \end{cases}$
  Nếu $b = 0$ thì $a = 0$, mâu thuẫn với $a^2 + b^2 \ne 0$. Do đó $b \ne 0$. Chọn $b = 2$ thì $a = 1$ và $c^2 + 4c - 41 = 0 \Leftrightarrow c = -2 \pm 3\sqrt{5}$. Ta được hai tiếp tuyến chung là $x + 2y - 2 \pm 3\sqrt{5} = 0$.

- **TH2:** $\begin{cases} 4a^2 + 4ac + c^2 = 9a^2 + 9b^2 \\ -4a + 3b + c = -2a - c \end{cases} \Leftrightarrow \begin{cases} 4ac + c^2 = 5a^2 + 9b^2 \\ 3b = 2a - 2c. \end{cases}$
  - Nếu $b = 0$ thì $\begin{cases} a = c \\ 4ac + c^2 = 5a^2 \end{cases} \Leftrightarrow a = c$. Có thể chọn $a = c = 1$, được tiếp tuyến chung $x + 1 = 0$.
  - Nếu $b \ne 0$, có thể chọn $b = 4$ thì
    $$\begin{cases} 4ac + c^2 = 5a^2 + 144 \\ a = 6 + c \end{cases} \Leftrightarrow \begin{cases} 4(6+c)c + c^2 = 5(6+c)^2 + 144 \\ a = 6 + c \end{cases} \Leftrightarrow \begin{cases} 36c + 324 = 0 \\ a = 6 + c \end{cases} \Leftrightarrow \begin{cases} c = -9 \\ a = -3. \end{cases}$$
    Ta được tiếp tuyến chung $3x - 4y + 9 = 0$.

Vậy có $4$ tiếp tuyến chung giữa $(C_1)$ và $(C_2)$ là $x + 1 = 0$, $x + 2y - 2 \pm 3\sqrt{5} = 0$, $3x - 4y + 9 = 0$.

**Lời giải đúng 2.** $(C_1)$ có tâm $I_1(2; 0)$ bán kính $R_1 = 3$; $(C_2)$ tâm $I_2(-4; 3)$, bán kính $R_2 = 3$.
- Xét tiếp tuyến chung $\Delta$ có dạng $\Delta : x = x_0$.
  $\Delta$ tiếp xúc $(C_1), (C_2) \Leftrightarrow \begin{cases} d(I_1, \Delta) = R_1 \\ d(I_2, \Delta) = R_2 \end{cases} \Leftrightarrow \begin{cases} \dfrac{|2 - x_0|}{1} = 3 \\ \dfrac{|-4 - x_0|}{1} = 3 \end{cases} \Leftrightarrow x_0 = -1$. Vậy $x + 1 = 0$ là một tiếp tuyến chung.
- Xét tiếp tuyến chung có dạng $\Delta : y = kx + m$. Đến đây giải như của *Phong* được $3$ tiếp tuyến chung nữa. Vậy có $4$ tiếp tuyến chung giữa $(C_1)$ và $(C_2)$.

*Nhận xét.* Khen ngợi các bạn ở Hà Nội, Bắc Ninh, Hưng Yên, Cà Mau đã phát hiện và phân tích đúng sai lầm.

*Kihivi*

---

## BÀI TOÁN "RỜI RẠC"

**Bài toán.** Một đề thi Toán ở một trường THPT gồm 3 bài: Hình học, Đại số và Tổ hợp. Có 100 em tham gia kỳ thi. Kết quả cho thấy: 80 em giải được bài Hình, 70 em giải được bài Đại, 50 em giải được bài Tổ hợp, 60 em giải được cả hai bài Hình và Đại, 50 em giải được cả bài Hình và Tổ hợp, 40 em giải được bài Đại và bài Tổ hợp. Có 30 em giải được cả ba bài. Hỏi có bao nhiêu em giải được ít nhất một bài?

**Lời giải.** Gọi $A$ là tập hợp các học sinh giải được bài Hình, $B$ là tập hợp các học sinh giải được bài Đại, $C$ là tập hợp các học sinh giải được bài Tổ hợp. Ta có:

$$|A \cup B \cup C| = |A| + |B| + |C| - |A \cap B| - |B \cap C| - |C \cap A| + |A \cap B \cap C| = 80 + 70 + 50 - 60 - 50 - 40 + 30 = 80.$$

Như vậy có $80$ em giải được ít nhất một bài thi.

**Các bạn có nhận xét gì về bài toán trên?**

*Phạm Quang Hùng (GV THPT chuyên Thái Bình)*
