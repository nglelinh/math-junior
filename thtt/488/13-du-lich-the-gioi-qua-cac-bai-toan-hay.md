---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay"
issue: 488
section: "Du lịch thế giới qua các bài toán hay"
author: "Trần Hữu Nam – Như Hoàng"
pages: "46"
permalink: /thtt/488/13-du-lich-the-gioi-qua-cac-bai-toan-hay/
lang: vi
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/488/photos/header-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

Trong bài kỳ này là lời giải các bài toán được đưa ra trong phần bài tập đề nghị ở TH&TT số 486, T12.2017.

## Bài 15 *(Canada Mathematical Olympiad 1999)*

**Đề bài.** Tìm tất cả các nghiệm thực của phương trình
$$4x^2 - 40[x] + 51 = 0 \qquad (1),$$
ở đó kí hiệu $[x]$ là số nguyên lớn nhất không vượt quá $x$.

**Giải.** Đặt $[x] = n \in \mathbb{Z}$, $\{x\} = \alpha \in [0; 1)$ thì $x = [x] + \{x\} = n + \alpha$. Khi đó (1) trở thành:
$$4(n+\alpha)^2 - 40n + 51 = 0 \Leftrightarrow 4\alpha^2 + 8n\alpha + 4n^2 - 40n + 51 = 0 \qquad (2).$$
Ta có $\Delta' = 16n^2 - 4(4n^2 - 40n + 51) = 160n - 204 = 16\left(10n - \dfrac{51}{4}\right) \ge 0 \Leftrightarrow n \ge \dfrac{51}{40} \Rightarrow n \ge 2$.

Do $\alpha \ge 0$ nên với $n \ge 2$, (2) có nghiệm $\alpha = -n + \sqrt{10n - \dfrac{51}{4}}$. Do $0 \le \alpha < 1$ nên ta phải có:
$$\begin{cases} -n + \sqrt{10n - \dfrac{51}{4}} \ge 0 \\[6pt] -n + \sqrt{10n - \dfrac{51}{4}} < 1 \end{cases}
\Leftrightarrow \begin{cases} 10n - \dfrac{51}{4} \ge n^2 \\[6pt] 10n - \dfrac{51}{4} < (n+1)^2 \end{cases}$$
$$\Leftrightarrow \begin{cases} n^2 - 10n + \dfrac{51}{4} \le 0 \\[6pt] n^2 - 8n + \dfrac{55}{4} > 0 \end{cases}
\Leftrightarrow \begin{cases} \dfrac{3}{2} \le n \le \dfrac{17}{2} \\[6pt] n < \dfrac{5}{2} \lor n > \dfrac{11}{2} \end{cases}$$
$$\overset{\text{do } n \in \mathbb{Z}}{\Longrightarrow} \begin{cases} 2 \le n \le 8 \\ n \le 2 \lor n \ge 6 \end{cases} \Leftrightarrow n \in \{2, 6, 7, 8\}.$$

Từ $x = [x] + \{x\} = n + \alpha = \sqrt{10n - \dfrac{51}{4}}$, ta tìm được các nghiệm thực của (1) là:
$$x \in \left\{\frac{\sqrt{29}}{2};\; \frac{3\sqrt{21}}{2};\; \frac{\sqrt{229}}{2};\; \frac{\sqrt{269}}{2}\right\}.$$

## Bài 16 *(Dutch Mathematical Olympiad 1998)*

**Đề bài.** Xét hoán vị $\sigma$ tùy ý của các số $0, 1, 2, 3, 4, 5, 6, 7, 8, 9$. Với mỗi bộ ba trong $8$ bộ ba, mỗi bộ ba gồm ba số hạng liên tiếp trong hoán vị $\sigma$, xét tổng của ba số này. Gọi $M(\sigma)$ là tổng lớn nhất trong $8$ tổng này *(ví dụ với $\sigma = (4, 6, 2, 9, 0, 1, 8, 5, 7, 3)$, ta có $8$ tổng là $12, 17, 11, 10, 9, 14, 20, 15$ và $M(\sigma) = 20$)*.

a) Tìm một hoán vị $\sigma_1$ sao cho $M(\sigma_1) = 13$.

b) Tồn tại hay không một hoán vị $\sigma_2$ sao cho $M(\sigma_2) = 12$?

**Giải.**

a) Có hoán vị $\sigma_1$ như vậy, ví dụ:
$$\sigma_1 = (9, 1, 3, 7, 2, 4, 6, 0, 5, 8),$$
có $M(\sigma_1) = 13$.

b) Không tồn tại hoán vị $\sigma_2$ nào mà $M(\sigma_2) = 12$.

Thật vậy, giả sử tồn tại hoán vị $\sigma_2$ mà $M(\sigma_2) = 12$. Suy ra tổng $9$ số hạng đầu tiên của $\sigma_2$ lớn nhất là $3 \cdot 12 = 36$ (coi tổng $9$ số hạng này là tổng của ba bộ, mỗi bộ gồm ba số hạng liên tiếp của $\sigma_2$). Mà tổng của $10$ số đã cho là $45$. Vậy số hạng cuối của $\sigma_2$ là $9$. Lập luận tương tự ta cũng suy ra số hạng đầu của $\sigma_2$ là $9$. Điều này là mâu thuẫn. Suy ra điều phải chứng minh.

*Trần Hữu Nam (Hà Nội)*

---

## Bài tập đề nghị

*Sau đây là bài tập đề nghị. Bạn đọc hãy thử giải chúng với nhiều lời giải nhất có thể và gửi lời giải về Tòa soạn TH&TT trước ngày 31.3.2018.*

**Bài 18.** Tìm số nguyên dương $n$ lớn nhất sao cho $n^3 + 100$ chia hết cho $n + 10$.

**Bài 19.** Đặt $f(x) = x^{x^x}$. Tìm hai chữ số tận cùng của số $f(17) + f(18) + f(19) + f(20)$.

*Như Hoàng (Hà Nội)*
