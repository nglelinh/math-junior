---
layout: thtt_article
title: "Dạy học phát triển phẩm chất, năng lực học sinh qua dạy bài tập sách giáo khoa"
slug: 04-day-hoc-phat-trien-pham-chat-nang-luc-hoc-sinh-qua-day-bai-tap-sach-giao-khoa
section: "Diễn đàn dạy học Toán"
author: "Võ Hữu Hà (GV THPT Cẩm Xuyên, Hà Tĩnh)"
issue: 496
month: "10"
year: 2018
magazine_pages: "12–14"
pages: [13, 14, 15]
lang: vi
permalink: /thtt/496/04-day-hoc-phat-trien-pham-chat-nang-luc-hoc-sinh-qua-day-bai-tap-sach-giao-khoa/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/496/photos/header-dd-day-hoc.webp' | relative_url }}" alt="Mục Diễn đàn dạy học Toán">
</figure>

Dạy học phát triển phẩm chất, năng lực học sinh là vấn đề khó, đang thu hút sự tìm tòi nghiên cứu của đội ngũ giáo viên và các nhà nghiên cứu về phương pháp dạy học. Trong khuôn khổ bài viết xin trao đổi cụ thể việc dạy một bài tập sách giáo khoa qua đó phát triển phẩm chất, năng lực cho học sinh.

Trong sách giáo khoa Đại số 10, phần "Bất đẳng thức và phương pháp chứng minh" có bài toán: *Cho các số $a, b$ không âm. Chứng minh rằng $\dfrac{a+b}{2}\cdot\dfrac{a^2+b^2}{2} \le \dfrac{a^3+b^3}{2}$. (*)*

**Lời giải.** Ta có $(*) \Leftrightarrow 2(a^3+b^3) \ge (a^2+b^2)(a+b) \Leftrightarrow (a^2-b^2)(a-b) \ge 0 \Leftrightarrow (a+b)(a-b)^2 \ge 0$, đúng với mọi $a, b$ có tổng không âm.

## Phát triển và tổng quát hóa bài toán

**Kết quả 1.** *Với $m, n$ là các số nguyên dương, ta có:*

$$\frac{a^m+b^m}{2}\cdot\frac{a^n+b^n}{2} \le \frac{a^{m+n}+b^{m+n}}{2}. \quad (1)$$

a) Nếu $m, n$ cùng lẻ thì (1) đúng với mọi $a, b$;
b) Nếu $m, n$ cùng chẵn thì (1) đúng với mọi $a, b$ cùng dấu;
c) Nếu $m, n$ không cùng chẵn lẻ thì (1) đúng với mọi $a, b$ có tổng không âm.

*Chứng minh.* Ta có $(1) \Leftrightarrow (a^m-b^m)(a^n-b^n) \ge 0$. Trường hợp a) và b) hiển nhiên. Trường hợp c), giả sử $m = 2m_1$ và $n = 2n_1+1$, phân tích liên tiếp $a^m - b^m$ thành nhân tử cho đến khi xuất hiện thừa số $(a^{m_i}-b^{m_i})$ với $m_i$ lẻ hoặc $(a+b)(a-b)$, ta đều có bất đẳng thức đúng.

**Kết quả 2.** *Cho $a, b \ge 0$ và $n_1, \dots, n_k \in \mathbb{N}^*$ có tổng bằng $n$. Ta có:*

$$\frac{a^{n_1}+b^{n_1}}{2}\cdot\frac{a^{n_2}+b^{n_2}}{2}\cdots\frac{a^{n_k}+b^{n_k}}{2} \le \frac{a^n+b^n}{2}. \quad (2)$$

**Kết quả 3.** *Với $m, n \in \mathbb{N}^*$, ta có:*

$$\frac{a^m+b^m+c^m}{3}\cdot\frac{a^n+b^n+c^n}{3} \le \frac{a^{m+n}+b^{m+n}+c^{m+n}}{3}. \quad (3)$$

(Đúng với mọi $a, b, c$ nếu $m, n$ cùng lẻ; mọi $a, b, c$ cùng dấu nếu $m, n$ cùng chẵn; mọi $a, b, c$ có $a+b, b+c, c+a \ge 0$ nếu $m, n$ khác tính chẵn lẻ).

**Kết quả 4 & 5.** *Cho $a_1, \dots, a_m \ge 0$ và $n_1, \dots, n_k \in \mathbb{N}^*$ có tổng bằng $n$. Ta có:*

$$\prod_{j=1}^k \frac{a_1^{n_j} + \dots + a_m^{n_j}}{m} \le \frac{a_1^n + \dots + a_m^n}{m}. \quad (5)$$

Đặc biệt khi $n_1 = \dots = n_k = 1$, ta được $\dfrac{a_1^n + \dots + a_m^n}{m} \ge \left(\dfrac{a_1+\dots+a_m}{m}\right)^n$.

**Kết quả 6.** *Cho $a, b \ge 0$ và $r, s \in \mathbb{Q}^+$. Ta có $\dfrac{a^r+b^r}{2}\cdot\dfrac{a^s+b^s}{2} \le \dfrac{a^{r+s}+b^{r+s}}{2}$ (6).* (Đặt $r = \dfrac{m}{n}, s = \dfrac{p}{q}$ và $x = a^{\frac{1}{nq}}, y = b^{\frac{1}{nq}}$ để đưa về (1)).

**Kết quả 7 (Tối ưu hóa).** *Với $\alpha \in [0; 1]$ và $m, n \in \mathbb{N}^*$, ta có:*

$$\frac{a^{m+n}+b^{m+n}}{2} \ge \frac{a^m+b^m}{2}\cdot\frac{a^n+b^n}{2} + \frac{\alpha}{4}(a^m-b^m)(a^n-b^n). \quad (7)$$

**Kết quả 8 & 9.** *Với các số thực không âm:*

$$\frac{a^3+b^3}{2}\cdot\frac{a+b}{2} \ge \left(\frac{a^2+b^2}{2}\right)^2 \quad (8); \qquad \frac{a^3+b^3+c^3}{3}\cdot\frac{a+b+c}{3} \ge \left(\frac{a^2+b^2+c^2}{3}\right)^2. \quad (9)$$

## Bài tập vận dụng

**Bài tập 1.** Vận dụng các kết quả thu được, hãy giải các bài toán sau:
1. Chứng minh rằng $\dfrac{a+b}{2}\cdot\dfrac{a^2+b^2}{2}\cdots\dfrac{a^n+b^n}{2} \le \dfrac{a^{\frac{n(n+1)}{2}} + b^{\frac{n(n+1)}{2}}}{2}$ với $a, b \ge 0,\ n \in \mathbb{N}^*$.
2. Chứng minh $\dfrac{a^5}{b} + \dfrac{b^5}{c} + \dfrac{c^5}{a} \ge (a^2+b^2+c^2)\left(\dfrac{a+b+c}{3}\right)^2$ với $a, b, c > 0$.
3. Chứng minh $\dfrac{a^3+b^3}{b+c} + \dfrac{b^3+c^3}{c+a} + \dfrac{c^3+a^3}{a+b} \ge \dfrac{(a+b)^2+(b+c)^2+(c+a)^2}{4}$ với $a, b, c > 0$.
4. Cho $a, b, c > 0$. Chứng minh $\sqrt{\dfrac{a^{10}+b^{10}}{a^6+b^6}} + \sqrt{\dfrac{b^{10}+c^{10}}{b^6+c^6}} + \sqrt{\dfrac{c^{10}+a^{10}}{c^6+a^6}} \ge a^2+b^2+c^2$.
5. Cho $a, b, c > 0$. Chứng minh $\sqrt{\dfrac{a^2+b^2+c^2}{3}} \le \sqrt[3]{\dfrac{a^3+b^3+c^3}{3}}$.
6. Cho $a, b, c > 0$. Chứng minh $\dfrac{a^3}{b} + \dfrac{b^3}{c} + \dfrac{c^3}{a} \ge ab+bc+ca + \dfrac{2017}{2018}\left[\dfrac{(a^2-b^2)(a-b)}{b} + \dfrac{(b^2-c^2)(b-c)}{c} + \dfrac{(c^2-a^2)(c-a)}{a}\right]$.
7. Chứng minh $\sqrt{\dfrac{a}{b+c}} + \sqrt{\dfrac{b}{c+a}} + \sqrt{\dfrac{c}{a+b}} \ge \dfrac{3\sqrt{3}}{\sqrt{a^3+b^3+c^3+3}}$ với $a, b, c > 0,\ abc = 1$.
8. Cho $a, b, c \ge 0$. Chứng minh $\sqrt{\dfrac{2a^5+b^5}{2a^3+b^3}} + \sqrt{\dfrac{2b^5+c^5}{2b^3+c^3}} + \sqrt{\dfrac{2c^5+a^5}{2c^3+a^3}} \ge a + b + c$.

**Bài tập 2.** Hãy tư duy theo hướng trên để phát triển các bài toán sau:
1. Với các số thực $a, b$ có tổng không âm: $a^3 + b^3 \ge a^2b + ab^2$.
2. Với các số thực dương $a, b$: $\dfrac{a}{\sqrt{b}} + \dfrac{b}{\sqrt{a}} \ge \sqrt{a} + \sqrt{b}$.
3. Gọi $AM$ là trung tuyến tam giác $ABC$ và $D$ là trung điểm đoạn $AM$. Chứng minh rằng a) $2\overrightarrow{DA} + \overrightarrow{DB} + \overrightarrow{DC} = \vec{0}$; b) $2\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} = 4\overrightarrow{OD}$ với $O$ tùy ý.
