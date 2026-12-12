---
layout: thtt_article
title: "Sai lầm ở đâu? (Giải đáp kỳ 568 – Kết quả là 18 hay 20?)"
slug: "sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Kihivi – Nguyễn Thanh Giang"
issue: 572
month: 2
year: 2025
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/572/sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Đáp án nào? *(Đề đăng trên TH&TT số 568, tháng 10 năm 2024)*

**Phân tích sai lầm:** Lời giải của *Thanh Huyền* sai ở bước cho rằng phương trình $x^2 - (1 - m)x + 2m = 0$ có hai nghiệm phân biệt $x_1, x_2 \in [-1; +\infty)$. Khi đó giả sử xảy ra trường hợp $x_2 > x_1 = -1$ thì ĐKXĐ:
$$\begin{cases} x + 1 \ge 0 \\ x^2 - (1 - m)x + 2m > 0 \end{cases} \Leftrightarrow \begin{cases} x \in [-1; +\infty) \\ x \in (-\infty; -1) \cup (x_2; +\infty) \end{cases} \Leftrightarrow x \in (x_2; +\infty).$$
Dẫn đến không có đường tiệm cận đứng $x = x_1 = -1$ mà chỉ có $x = x_2$.

**Lời giải đúng như sau:** ĐKXĐ: $\begin{cases} x + 1 \ge 0 \\ x^2 - (1 - m)x + 2m > 0. \end{cases}$

Do $5 + 6\sqrt{x + 1} > 0, \ \forall x \ge -1$ nên đồ thị hàm số đã cho có hai đường tiệm cận đứng khi và chỉ khi phương trình $x^2 - (1 - m)x + 2m = 0$ có hai nghiệm phân biệt $x_1, x_2$ lớn hơn $-1$:
$$\Leftrightarrow \begin{cases} \Delta > 0 \\ (x_1 + 1) + (x_2 + 1) > 0 \\ (x_1 + 1)(x_2 + 1) > 0 \end{cases} \Leftrightarrow \begin{cases} m^2 - 10m + 1 > 0 \\ 1 - m + 2 > 0 \\ 2m + 1 - m + 1 > 0 \end{cases} \Leftrightarrow \begin{cases} m > 5 + 2\sqrt{6} \text{ hoặc } m < 5 - 2\sqrt{6} \\ m < 3 \\ m > -2 \end{cases} \Leftrightarrow -2 < m < 5 - 2\sqrt{6}.$$
Suy ra $m$ có $2$ giá trị nguyên, chọn đáp án B.

*Nhận xét.* Rất tiếc là không có bạn nào phát hiện được sai lầm trong lời giải của bạn *Thanh Huyền*! — *Kihivi*

## Kết quả là 18 hay 20?

Trong đề kiểm tra có bài toán: *Có thể lập được bao nhiêu số có 3 chữ số đôi một khác nhau từ các chữ số của tập $A = \{1; 2; 5; 7; 8\}$ sao cho số đó nhỏ hơn $278$?*

Sau giờ kiểm tra Hưng và Hà trao đổi với nhau. Hưng có kết quả lập được là $20$ số, Hà có kết quả lập được là $18$ số. Hà tự tin kết quả mình làm là đúng và trình bày lời giải cho Hưng như sau:

Số cần lập có dạng $\overline{1ab}$ hoặc $\overline{2ab}$.
- Xét số có dạng $\overline{1ab}$: Lấy $2$ chữ số trong $4$ chữ số của tập $A \setminus \{1\}$ có $A_4^2 = 12$ cách. Suy ra trường hợp này các số lập được là $12$.
- Xét số có dạng $\overline{2ab}$: Số cần lập nhỏ hơn $278$ nên $a$ chỉ có thể là chữ số $1$ hoặc $5$, suy ra $a$ có hai cách chọn; có $3$ cách chọn $b \in A \setminus \{2; a\}$. Suy ra trường hợp này các số lập được là $2 \times 3 = 6$.

Do đó các số cần tìm là $12 + 6 = 18$. Vậy có $18$ số có ba chữ số đôi một khác nhau nhỏ hơn $278$ lập từ các chữ số đã cho.

*Theo bạn lời giải của Hà có đúng không? Kết quả các số lập được là $18$ hay $20$?*

— *Nguyễn Thanh Giang (Trường THPT chuyên Hưng Yên)*
