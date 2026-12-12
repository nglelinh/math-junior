---
layout: thtt_article
title: "Phân số Ai Cập"
slug: "10-phan-so-ai-cap"
section: "Bạn có biết"
author: "Xuân Đài (TP. Hồ Chí Minh)"
issue: 295
month: "01"
year: 2002
magazine_pages: "21, tiếp tr. 23"
pages: "21, 23"
lang: vi
permalink: /thtt/295/10-phan-so-ai-cap/
---

Các bạn đã học phân số từ tiểu học và các bạn luôn gặp phân số trong môn toán, trong các môn học khác và trong đời sống. Nhưng chắc các bạn không ngờ có một bài toán về phân số trông khá đơn giản, được nêu ra cách đây hàng ngàn năm mà đến nay vẫn không hẳn là bài toán dễ với chúng ta, hơn thế nữa từ đó đã nảy sinh bài toán mới chưa có lời giải. Đó là bài toán *Phân số Ai Cập*.

Cách đây gần $4000$ năm, người Ai Cập đã sử dụng rộng rãi phân số dạng $\dfrac{1}{n}$ ($n$ là số nguyên dương); họ luôn viết các phân số (trừ phân số $\dfrac{2}{3}$) thành tổng của các phân số có dạng $\dfrac{1}{n}$ với các số $n$ khác nhau. Vì vậy các phân số dạng $\dfrac{1}{n}$ gọi là phân số Ai Cập. Ví dụ:
$$\frac{2}{73} = \frac{1}{60} + \frac{1}{219} + \frac{1}{365}; \qquad \frac{3}{11} = \frac{1}{6} + \frac{1}{11} + \frac{1}{66}.$$
Cách viết này đến nay vẫn rất cần thiết để giải nhiều bài toán trong toán học và vật lí học.

Năm 1880, nhà toán học Anh J. J. Sylvester (1814–1897) chứng minh rằng: *Mọi phân số thực thụ $\dfrac{a}{b}$ (tức là phân số có tử số nhỏ hơn mẫu số, $a < b$) đều có thể viết dưới dạng tổng của các phân số Ai Cập khác nhau.*

Chứng minh khá đơn giản bằng quy nạp.

Thực vậy, hiển nhiên định lí đúng với $a = 1$.

Giả sử định lí đúng với mọi phân số thực thụ có tử số nhỏ hơn $a$. Gọi $\dfrac{1}{q}$ là phân số Ai Cập lớn nhất trong các phân số nhỏ hơn $\dfrac{a}{b}$, tức là:
$$\frac{1}{q} < \frac{a}{b} < \frac{1}{q - 1}.$$
Suy ra $0 < aq - b < a$ và $\dfrac{a}{b} = \dfrac{1}{q} + \dfrac{aq - b}{bq}$.

Theo giả thiết quy nạp thì $\dfrac{aq - b}{bq}$ là tổng của các phân số Ai Cập khác nhau, trong các số hạng đó không có phân số nào bằng $\dfrac{1}{q}$ được vì nếu trái lại sẽ dẫn đến $b \le aq - b < a$. Do vậy $\dfrac{a}{b}$ được viết thành tổng của các phân số Ai Cập khác nhau, đpcm.

Phép chứng minh trên đây cho ta một *thuật toán* để viết mọi phân số thực thụ $\dfrac{a}{b}$ dưới dạng tổng của nhiều phân số Ai Cập. Ví dụ: cho phân số $\dfrac{3}{7}$. Lấy số nguyên nhỏ nhất mà lớn hơn $\dfrac{7}{3}$ được $\dfrac{9}{3} = 3$ (ta gọi là làm tròn tăng số $\dfrac{7}{3}$ được $3$), từ đó $\dfrac{3}{7} - \dfrac{1}{3} = \dfrac{2}{21}$. Tiếp tục làm tròn tăng $\dfrac{21}{2}$ được $\dfrac{22}{2} = 11$, ta có:
$$\frac{2}{21} - \frac{1}{11} = \frac{1}{231}, \quad \text{do đó } \frac{3}{7} = \frac{1}{3} + \frac{1}{11} + \frac{1}{231}.$$

Chú ý rằng một phân số thực thụ có thể viết nhiều cách dưới dạng tổng của các phân số Ai Cập khác nhau. Chẳng hạn ta cũng có:
$$\frac{2}{9} = \frac{1}{6} + \frac{1}{18} = \frac{1}{5} + \frac{1}{45}; \qquad \frac{3}{7} = \frac{1}{4} + \frac{1}{7} + \frac{1}{28}.$$
Những tổng này có thể tìm ra theo phương pháp nào, bạn thử suy nghĩ xem? Và có thể viết cách khác nữa các phân số $\dfrac{2}{9}, \dfrac{3}{7}$ dưới dạng tổng của các phân số Ai Cập khác nhau không?

Gần đây, nhà toán học Hungary P. Erdős nêu ra một giả thuyết: *"Nếu $n$ là số tự nhiên lớn hơn $4$ thì $\dfrac{4}{n}$ có thể viết dưới dạng tổng của ba phân số Ai Cập khác nhau."*

Giả thuyết chưa được chứng minh, mà cũng chưa bác bỏ được. Chỉ mới thấy rằng giả thuyết đúng trong một số trường hợp, chẳng hạn như:
$$\frac{4}{3m + 2} = \frac{1}{m + 1} + \frac{1}{3m + 2} + \frac{1}{(m + 1)(3m + 2)},$$
$$\frac{4}{4m + 3} = \frac{1}{m + 2} + \frac{1}{(m + 1)(m + 2)} + \frac{1}{(m + 1)(4m + 3)},$$
$$\frac{4}{8m + 5} = \frac{1}{2(m + 1)} + \frac{1}{2(m + 1)(3m + 2)} + \frac{1}{2(3m + 2)(8m + 5)}.$$

Bạn hãy kiểm tra các đẳng thức trên và có thể tìm những đẳng thức khác minh họa cho giả thuyết này chăng?

Người ta thấy rằng để chứng minh *giả thuyết Erdős*, chỉ cần chứng minh rằng: *"Nếu $p$ là số nguyên tố có dạng $24m + 1$ thì $\dfrac{4}{p}$ là tổng của ba phân số Ai Cập khác nhau."*

Để hiểu rõ hơn về phân số Ai Cập, bạn hãy làm một số bài tập sau:

1. Viết phân số $\dfrac{13}{14}$ dưới dạng tổng của các phân số Ai Cập khác nhau.
2. Chứng minh rằng $\dfrac{8}{11}$ không thể viết dưới dạng tổng của ít hơn $4$ phân số Ai Cập khác nhau.
3. Chứng minh rằng nếu $p$ là số nguyên tố thì $\dfrac{2}{p}$ có thể viết một cách duy nhất dưới dạng tổng của hai phân số Ai Cập khác nhau.
