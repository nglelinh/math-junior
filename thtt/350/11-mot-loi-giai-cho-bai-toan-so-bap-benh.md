---
layout: thtt_article
title: "Một lời giải cho bài toán số bập bênh"
slug: "11-mot-loi-giai-cho-bai-toan-so-bap-benh"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Quốc Khánh (SV K9, hệ CNTN ĐHKHTN – ĐHQG Hà Nội)"
issue: 350
month: "08"
year: 2006
magazine_pages: "29–31"
pages: "29–31"
lang: vi
permalink: /thtt/350/11-mot-loi-giai-cho-bai-toan-so-bap-benh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/350/photos/banner-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

*Trên THTT số 341 (11/2005), thầy Phạm Văn Hùng giới thiệu bài toán về «số bập bênh». Bài viết này trình bày một lời giải trọn vẹn xác định cấu trúc tổng quát và đếm chính xác số các số bập bênh có $n$ chữ số bằng dãy Fibonacci.*

### Bài toán 1 (Số bập bênh)

*Một số tự nhiên gọi là **bập bênh** nếu khi nhân với $9$ ta được chính số đó viết theo thứ tự ngược lại các chữ số (ví dụ $1089 \times 9 = 9801$). Hãy tìm tất cả các số bập bênh có $n$ chữ số và tính số các số bập bênh có $n$ chữ số.*

**Lời giải.** Xét dãy Fibonacci $\{f_n\}$ với $f_0 = 0, f_1 = 1, f_{n+2} = f_{n+1} + f_n$. Gọi $S_n$ là số các số bập bênh có $n$ chữ số. Ta chứng minh $1089$ là số bập bênh nhỏ nhất và với mọi $n \ge 4$ thì $S_n = f_{\left[\frac{n}{2}\right] - 1}$.

Xét $n \ge 4$ và số $\overline{a_1 a_2 \dots a_n}$ thỏa mãn:

$$9\left(\overline{a_1 a_2 \dots a_n}\right) = \overline{a_n \dots a_2 a_1} \qquad (1).$$

Suy ra $a_1 = 1, a_n = 9$. Thay vào $(1)$ được $80 + 9\left(\overline{a_2 a_3 \dots a_{n-1} 0}\right) = \overline{a_{n-1} \dots a_2 0} \Rightarrow a_2 < 2$, tức $a_2 \in \{0, 1\}$.

- **Nếu $a_2 = 1$:** Lấy $(1)$ theo $\bmod\ 100$ suy ra $a_{n-1} = 7$, thay vào $(1)$ dẫn đến vế trái lớn hơn $99 \cdot 10^{n-2} >$ vế phải (loại).
- **Nếu $a_2 = 0$:** Lấy $(1)$ theo $\bmod\ 100$ suy ra $a_{n-1} = 8$, thay vào $(1)$ thu được $a_3 > 7 \Rightarrow a_3 \in \{8, 9\}$. Gọi $K_n$ và $T_n$ lần lượt là số nghiệm ứng với $a_3 = 8$ và $a_3 = 9$, thì $S_n = K_n + T_n$.

**i) Tính $K_n$ ($a_3 = 8$):** Có $K_5 = K_6 = 0$. Với $n \ge 7$:

$$9\left(\overline{a_4 \dots a_{n-3}}\right) = 8 \cdot 10^{n-6} + \overline{a_{n-3} \dots a_4} \qquad (2),$$

suy ra $a_4 \ge 8$; thử trực tiếp loại $a_4 = 8$ nên $a_4 = 9$, cho $K_7 = 0, K_8 = 1$ (số $108901089$). Với $n > 9$ rút về $9\left(\overline{a_5 \dots a_{n-4}}\right) = \overline{a_{n-4} \dots a_5}$ (chính là một số bập bênh có không quá $n - 8$ chữ số kể cả số $0$ ở hai đầu), nên:

$$K_n = \sum_{k=4}^{\left[\frac{n}{2}\right]} S_{n - 2k}.$$

**ii) Tính $T_n$ ($a_3 = 9$):** Có $T_5 = 1$ ($10989$), $T_6 = 1$ ($109989$). Với $n \ge 6$, lấy $(1) \bmod 1000$ cho $a_{n-2} = 9$ và:

$$9\left(\overline{a_4 \dots a_{n-3}}\right) = 8 \cdot 10^{n-6} - 8 + \overline{a_{n-3} \dots a_4} \qquad (3).$$

Với $n \ge 7$ suy ra $a_4 \in \{8, 9\}$:
- Nếu $a_4 = 8$ thì $a_{n-3} = 0$, đưa về phương trình dạng $(2)$ với $n - 2$ chữ số $\Rightarrow K_{n-2}$ nghiệm.
- Nếu $a_4 = 9$ thì đưa về phương trình dạng $(3)$ với $n - 2$ chữ số $\Rightarrow T_{n-2}$ nghiệm.

Vậy $T_n = K_{n-2} + T_{n-2} = S_{n-2}$. Tổng hợp lại ta thu được hệ thức truy hồi:

$$S_n = K_n + T_n = S_{n-2} + \sum_{k=4}^{\left[\frac{n}{2}\right]} S_{n - 2k}.$$

Đối chiếu điều kiện đầu và hệ thức truy hồi của dãy Fibonacci, ta suy ra $S_n = f_{\left[\frac{n}{2}\right] - 1}$ với mọi $n \ge 4$.

Đặt dãy số bập bênh cơ sở $p_1 = 1089$, $p_2 = 10989$, $\dots$, $p_m = 10\underbrace{99\dots 9}_{m-1\text{ chữ số }9}89$. Sơ đồ chứng minh cho dạng tổng quát của mọi số bập bênh là ghép đối xứng:

$$\overline{p_{m_1} p_{m_2} \dots p_{m_k} p_{m_{k+1}} p_{m_k} \dots p_{m_2} p_{m_1}}$$

(có thể chèn các khối chữ số $0$ đối xứng nhau). $\square$

### Mở rộng và các bài toán về số đặc biệt

Nếu định nghĩa số *$a$-bập bênh* (nhân với $a$ được số viết ngược lại) thì $a \in \{1, 4, 9\}$. Với $a = 4$, số $2178$ ($2178 \times 4 = 8712$) đóng vai trò tương tự $1089$, và có kết quả đẹp:

- **Bài toán 2:** Có bao nhiêu số $4$-bập bênh thì cũng có bấy nhiêu số $9$-bập bênh (cùng số chữ số).
- **Bài toán 3 (Số đung đưa):** Số nguyên dương có hai chữ số kề nhau bất kì gồm một chữ số $0$ và một chữ số khác $0$, hàng đơn vị khác $0$. Tìm tất cả $n \in \mathbb{N}^*$ không có bội nào là số đung đưa.
- **Bài toán 4 (Số luân phiên):** Số nguyên dương có hai chữ số kề nhau bất kì gồm một chẵn và một lẻ. Tìm tất cả $n \in \mathbb{N}^*$ không có bội nào là số luân phiên.
- **Bài toán 5 (Số bướng bỉnh):** Cho $a, b, c \in \mathbb{N}$ đôi một nguyên tố cùng nhau. Số tự nhiên gọi là «bướng bỉnh» nếu không biểu diễn được dưới dạng $xab + ybc + zca$ ($x, y, z \in \mathbb{N}$). Có bao nhiêu số bướng bỉnh?
- **Bài toán 6 (Số kim cương):** Số nguyên dương gọi là «kim cương 2005» nếu trong biểu diễn thập phân có $2005$ chữ số $9$ liên tiếp. Dãy $\{a_n\}$ tăng ngặt các số nguyên dương thỏa mãn $a_n < nC$ ($C > 0$ cố định). Chứng minh dãy $\{a_n\}$ có chứa vô hạn số «kim cương 2005» hay không?
