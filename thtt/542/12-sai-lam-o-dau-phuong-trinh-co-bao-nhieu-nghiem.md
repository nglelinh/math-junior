---
layout: thtt_article
title: "Sai lầm ở đâu?: Phương trình có bao nhiêu nghiệm?"
slug: sai-lam-o-dau-phuong-trinh-co-bao-nhieu-nghiem
section: "Sai lầm ở đâu?"
author: "Kihivi, Nguyễn Văn Xá"
issue: 542
month: 8
year: 2022
magazine_pages: "47"
pages: "49"
lang: vi
permalink: /thtt/542/sai-lam-o-dau-phuong-trinh-co-bao-nhieu-nghiem/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/542/photos/sec-sai-lam.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

## GIẢI ĐÁP: LỜI GIẢI CÓ ĐÚNG KHÔNG?
*(Đề đăng trên TH&TT số 538, tháng 4 năm 2022)*

**Phân tích sai lầm.** Biểu thức $P$ có số hạng $-400x^{14}$ nên học sinh chỉ nghĩ khi nào biểu thức $P$ sau rút gọn không có số hạng chứa $x^{14}$. Học sinh đã mắc sai lầm khi khai triển và rút gọn biểu thức $Q$ và $R$ có thể có trường hợp các lũy thừa có cùng số mũ, chẳng hạn khai triển $Q$ có số hạng $ax^n$, khai triển $R$ có số hạng $bx^n$. Khi đó:
- Nếu $a + b = 0$ thì khai triển $P$ sau rút gọn không có số hạng chứa $x^n$, khi đó số số hạng của khai triển $P$ giảm đi $2$ số hạng.
- Nếu $a + b \ne 0$ thì khai triển $P$ sau rút gọn có số hạng chứa $x^n$, khi đó số số hạng của khai triển $P$ giảm đi $1$ số hạng.

**Lời giải đúng như sau.** Ta tìm các số hạng có cùng lũy thừa $x^n$ trong các khai triển $Q$ và $R$, tức là tìm $k, m$ thỏa mãn:
$$\begin{cases} 20 - 3k = 30 - 4m \quad (1) \\ k, m \in \mathbb{N} \\ 0 \le k \le 20; \, 0 \le m \le 10. \end{cases}$$
Từ (1) ta có: $4m = 3k + 10$, $0 \le 4m \le 40 \Rightarrow 0 \le 3k + 10 \le 40 \Rightarrow 0 \le k \le 10$.

Lại có $(1) \Rightarrow k$ chia hết cho $2$, không chia hết cho $4 \Rightarrow k \in \{2; 6; 10\}$.
- Với $k = 2; m = 4$: hệ số của $x^{14}$ là $C_{20}^2 + C_{10}^4 - 400 = 0 \Rightarrow$ sau khi khai triển và rút gọn $P$ không có số hạng chứa $x^{14}$.
- Với $k = 6; m = 7$: hệ số của $x^2$ là $C_{20}^6 - C_{10}^7 \ne 0$.
- Với $k = 10; m = 10$: hệ số của $x^{-10}$ là $C_{20}^{10} + C_{10}^{10} \ne 0$.

Do đó khai triển $P$ có: $21 + 11 - 2 - 1 - 1 = 28$ số hạng. Chọn **A**.

**Nhận xét.** Hoan nghênh hai bạn đã phát hiện được sai lầm và đưa ra lời giải đúng: Lê Ngô Nhật Huy (TP. Bến Tre, Bến Tre) và Nguyễn Hùng Cường (TX. An Nhơn, Bình Định).

*KIHIVI*

---

## PHƯƠNG TRÌNH CÓ BAO NHIÊU NGHIỆM?

**Đề bài:** *Phương trình $2^{x^2 - 2x - 2} \cdot 3^{x^2 - 2x} = 18$ có bao nhiêu nghiệm?*

**A.** $0$ &emsp; **B.** $1$ &emsp; **C.** $2$ &emsp; **D.** $4$.

**Lời giải của bạn Tú:** Ta biến đổi
$$\begin{aligned}
&2^{x^2 - 2x - 2} \cdot 3^{x^2 - 2x} = 18 \\
&\Leftrightarrow 2^{x^2 - 2x - 2} \cdot 3^{x^2 - 2x} = 2 \cdot 3^2 \\
&\Leftrightarrow \begin{cases} x^2 - 2x - 2 = 1 \\ x^2 - 2x = 2 \end{cases} \Leftrightarrow \begin{cases} x^2 - 2x - 3 = 0 \\ x^2 - 2x - 2 = 0. \end{cases}
\end{aligned}$$
Hệ phương trình này vô nghiệm nên phương trình ban đầu vô nghiệm. Chọn đáp án **A**.

**Các bạn có đồng ý với lời giải của bạn Tú không?**

*NGUYỄN VĂN XÁ (GV THPT Yên Phong số 2, Bắc Ninh)*
