---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 93 – Bài toán 95)"
slug: "nhieu-cach-giai-cho-mot-bai-toan-93-95"
section: "Nhiều cách giải cho một bài toán"
author: "Trần Đức Phương – Lê Mai – Trần Văn Hạnh"
issue: 573
month: 3
year: 2025
magazine_pages: "45"
pages: "45"
lang: vi
permalink: /thtt/573/nhieu-cach-giai-cho-mot-bai-toan-93-95/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/photos/sec-nhieucachgiai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

### Giải bài toán 93

*Cho hình hộp $ABCD.A'B'C'D'$. Gọi $M$ và $N$ lần lượt là trung điểm của $CD$ và $DD'$; $G$ và $G'$ lần lượt là trọng tâm của các tứ diện $A'D'MN$ và $BCC'D'$. Chứng minh rằng đường thẳng $GG'$ và mặt phẳng $(ABB'A')$ song song với nhau.*

**Lời giải** *(Trần Đức Phương, GV THPT Giao Thủy, Nam Định).*

- **Cách 1 (Vectơ đồng phẳng).** Để chứng minh đường thẳng $AB$ song song hoặc nằm trong mặt phẳng $(P)$, ta lấy trong $(P)$ hai vectơ $\vec{a}, \vec{b}$ không cùng phương rồi chứng minh $\overrightarrow{AB}, \vec{a}, \vec{b}$ đồng phẳng và có một điểm thuộc $AB$ không thuộc $(P)$. Ta có:
  $$\begin{aligned}
  \overrightarrow{GG'} &= \overrightarrow{AG'} - \overrightarrow{AG} = \frac{1}{4}\left(\overrightarrow{AB} + \overrightarrow{AC} + \overrightarrow{AC'} + \overrightarrow{AD'}\right) - \frac{1}{4}\left(\overrightarrow{AA'} + \overrightarrow{AD'} + \overrightarrow{AM} + \overrightarrow{AN}\right) \\
  &= \frac{1}{4}\left(\overrightarrow{A'B} + \overrightarrow{D'C} + \overrightarrow{MC'} + \overrightarrow{ND'}\right) = \frac{5}{8}\overrightarrow{AB} - \frac{1}{8}\overrightarrow{AA'}.
  \end{aligned}$$
  Khi đó $\overrightarrow{GG'},\ \overrightarrow{AB},\ \overrightarrow{AA'}$ đồng phẳng. Mặt khác $G \notin (ABB'A')$ nên $GG' \parallel (ABB'A')$.

- **Cách 2 (Sử dụng định lí Thalès đảo).** Gọi $E$ và $E'$ lần lượt là trọng tâm của các tam giác $D'MN$ và $CC'D'$. Ta có $A'E$ và $BE'$ chéo nhau và
  $$\frac{A'G}{A'E} = \frac{BG'}{BE'} = \frac{3}{4} \Rightarrow \frac{A'G}{BG'} = \frac{A'E}{BE'} = \frac{GE}{G'E'}.$$
  Suy ra $A'B,\ GG',\ EE'$ cùng song song với một mặt phẳng. Mà $A'B \subset (ABB'A')$ và $EE' \subset (CDD'C') \Rightarrow EE' \parallel (ABB'A')$. Vậy $GG' \parallel (ABB'A')$.

- **Cách 3 (Sử dụng khoảng cách từ một điểm đến mặt phẳng).** Gọi $E = A'G \cap (D'MN)$ và $E' = BG' \cap (CC'D')$. Ta có:
  $$\frac{d(G; (D'MN))}{d(A'; (D'MN))} = \frac{EG}{EA'} = \frac{1}{4}, \qquad \frac{d(G'; (CC'D'))}{d(B; (CC'D'))} = \frac{E'G'}{E'B} = \frac{1}{4}.$$
  Mà $d(A'; (D'MN)) = d(B; (CC'D')) \Rightarrow d(G; (D'MN)) = d(G'; (CC'D'))$. Suy ra $GG' \parallel (CC'D') \Rightarrow GG' \parallel (ABB'A')$.

- **Cách 4 (Sử dụng hai mặt phẳng song song).** Gọi $D_1$ thỏa mãn $\overrightarrow{A'D_1} = \dfrac{3}{4}\overrightarrow{A'D'}$. Dựng mặt phẳng $(\alpha)$ đi qua $D_1$ và song song với $(D'MN)$ thì $G \in (\alpha)$. Ta có $(\alpha) \parallel (CC'D')$ và $(\alpha) \cap BC = C_1$ thỏa mãn $\overrightarrow{BC_1} = \dfrac{3}{4}\overrightarrow{BC}$. Suy ra $G' \in (\alpha)$. Vậy $GG' \subset (\alpha)$, mà $(\alpha) \parallel (ABB'A') \Rightarrow GG' \parallel (ABB'A')$.

*Nhận xét (Lê Mai, Hà Nội):* Kỳ này Tòa soạn không nhận được bài nào cho chuyên mục này.

---

### Đề bài toán 95

*Mời các bạn gửi lời giải Bài toán 95 về Tòa soạn Tạp chí TH&TT trước ngày 30/4/2025.*

**Bài toán 95.** Cho các số thực dương $x, y$ thỏa mãn $x + y \le 1$. Tìm giá trị nhỏ nhất của biểu thức:
$$S = \frac{1}{x^2 + y^2} + \frac{7}{4xy} + 4xy.$$
*(Đề thi tuyển sinh lớp 10 THPT năm học 2024–2025, Quảng Ngãi — Trần Văn Hạnh, GV Đại học Phạm Văn Đồng, Quảng Ngãi)*
