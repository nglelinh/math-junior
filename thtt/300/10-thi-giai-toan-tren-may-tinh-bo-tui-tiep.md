---
layout: thtt_article
title: "Thi giải toán trên máy tính bỏ túi (Tiếp theo kì trước)"
slug: "10-thi-giai-toan-tren-may-tinh-bo-tui-tiep"
section: "Các kì thi toán"
author: "Tạ Duy Phượng (Viện Toán học)"
issue: 300
month: "06"
year: 2002
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/300/10-thi-giai-toan-tren-may-tinh-bo-tui-tiep/
---

**Bài 7.** *Tìm phân số $\dfrac{m}{n}$ với $m$ và $n$ là số tự nhiên có hai chữ số sao cho $\left|\dfrac{m}{n} - \sqrt{2}\right|$ là nhỏ nhất (xấp xỉ tốt nhất số vô tỉ $\sqrt{2}$).*

**Lời giải.** Với $n$ cố định, tồn tại $m_0$ thỏa mãn $\dfrac{m_0}{n} < \sqrt{2} < \dfrac{m_0 + 1}{n}$, suy ra $m_0 = [n\sqrt{2}]$. Tử số tốt nhất $m(n)$ là một trong hai giá trị $[n\sqrt{2}]$ hoặc $[n\sqrt{2}] + 1$.

Dùng máy tính kiểm tra với $n = 10, 11, \ldots, 70$ (vì $71\sqrt{2} \approx 100{,}4$ nên $n \ge 71$ cho tử số có $3$ chữ số), phân số xấp xỉ $\sqrt{2}$ tốt nhất là $\dfrac{99}{70}$ với sai số $\dfrac{99}{70} - \sqrt{2} \approx 0{,}000072152\ldots$

*Lời bình 1.* Từ số thập phân tuần hoàn $1,(41) = \dfrac{140}{99}$ (sai số $-0{,}000072148$, tử có $3$ chữ số), nhận xét rằng nếu $x \approx \sqrt{2}$ thì $\dfrac{2}{x} \approx \sqrt{2}$, chọn $x = \dfrac{140}{99}$ ta thu được $\dfrac{2}{x} = \dfrac{99}{70}$.

*Lời bình 2.* Từ $\dfrac{m}{n} \approx \sqrt{2} \implies m^2 \approx 2n^2$, ta xét phương trình Pell $m^2 - 2n^2 = \pm 1$. Với $m^2 - 2n^2 = 1$, từ nghiệm $(m_0, n_0)$ ta sinh nghiệm mới $m = 3m_0 + 4n_0$, $n = 2m_0 + 3n_0$, thu được dãy phân số xấp xỉ:
$$\frac{3}{2}; \; \frac{17}{12}; \; \frac{99}{70}; \; \frac{577}{408}; \; \frac{3363}{2378}; \; \frac{19601}{13860}; \; \frac{114243}{80782}.$$
Chẳng hạn $\dfrac{114243}{80782} - \sqrt{2} \approx 0{,}000000000$. Tương tự với $m^2 - 2n^2 = -1$.

*Lời bình 3.* Khai triển liên phân số:
$$\sqrt{2} = 1 + \cfrac{1}{2 + \cfrac{1}{2 + \cfrac{1}{2 + \cdots}}}.$$
Cắt cụt liên phân số ta nhận được các xấp xỉ hữu tỉ tốt, chẳng hạn $1 + 1/(2 + 1/(2 + 1/(2 + 1/(2 + 1/2)))) = \dfrac{99}{70}$ (có thể dùng phím `a b/c` trên máy tính).

**Bài 8.** *Tìm phân số $\dfrac{m}{n}$ với $m, n$ là các số tự nhiên có ba chữ số sao cho $\dfrac{m}{n}$ gần với $\pi$ nhất.*

*Đáp số:* $\dfrac{355}{113}$, sai số $\dfrac{355}{113} - \pi \approx 0{,}000000267$.

*Lời bình 1.* Sau xấp xỉ cổ điển $\dfrac{22}{7}$ của Ác-si-mét là $\dfrac{355}{113}$, tiếp theo là $\dfrac{103993}{33102}$ $\left(\dfrac{103993}{33102} - \pi \approx -0{,}000000001\right)$ và $\dfrac{104348}{33215}$ $\left(\dfrac{104348}{33215} - \pi \approx 0{,}000000000\right)$.

*Lời bình 2.* Từ liên phân số $\pi = 3 + 1/(7 + 1/(15 + 1/(1 + 1/(292 + 1/(1 + \ldots)))))$, các giản phân tương ứng cho $\dfrac{355}{113}$, $\dfrac{103993}{33102}$ và $\dfrac{104348}{33215}$.

**Bài 9** *(Bài toán cầu phương gần đúng hình tròn)*: *Tìm số hữu tỉ $R = \dfrac{m}{n}$ ($m, n$ có không quá hai chữ số) sao cho hình vuông nội tiếp hình tròn bán kính $R$ có diện tích gần với diện tích hình tròn bán kính $1$ nhất.*

**Bài 10.** *Với giá trị tự nhiên nào của $n$ thì $1{,}01^{n-1} < n - 1$ và $1{,}01^n > n$?*

**Lời giải.** Dùng quy tắc gấp đôi lũy thừa trên máy tính (`[×]` `[M+]`):
- $1{,}01^2 \approx 1{,}02 < 2$; $1{,}01^4 \approx 1{,}04 < 4$; ...;
- $1{,}01^{512} \approx 163{,}1 < 512$; $1{,}01^{1024} \approx 26612{,}5 > 1024$.

Suy ra $512 < n < 1024$. Áp dụng phương pháp chia đôi: $1{,}01^{768} \approx 2083{,}603436 > 768 \implies 512 < n < 768$. Tiếp tục thu hẹp đến $650 < n < 652$: có $1{,}01^{651} \approx 650{,}4506207 < 651$ và $1{,}01^{652} \approx 656{,}9551269 > 652$.

*Đáp số:* $n = 652$ *(bản in gốc ghi $651$)*.

**Bài 11.** *Tìm tất cả các số tự nhiên $n$ có ba chữ số sao cho $n^{69}$ bắt đầu bằng $1986$ và $n^{121}$ bắt đầu bằng $3333$.*

**Lời giải.** Do $1 = 4 \times 121 - 7 \times 69$ nên:
$$n = \frac{(n^{121})^4}{(n^{69})^7} = \frac{(3333\ldots)^4}{(1986\ldots)^7}.$$
Suy ra tồn tại số nguyên $M$ để:
$$\frac{3333^4}{1987^7} \cdot 10^M < n < \frac{3334^4}{1986^7} \cdot 10^M.$$
Đặt $m = M - 9$ để tránh tràn số thập phân trên máy tính:
$$\frac{3{,}333^4}{1{,}987^7} \cdot 10^m < n < \frac{3{,}334^4}{1{,}986^7} \cdot 10^m.$$
Tính trên máy cho $1{,}009151070 \cdot 10^m < n < 1{,}013929299 \cdot 10^m$. Vì $n$ có $3$ chữ số nên $m = 2$ và $n = 101$.

*Đáp số:* $n = 101$.

**Kết luận.** Những bài toán trên thể hiện ba tiêu chuẩn: (1) tính sáng tạo và độc đáo của toán học; (2) tư duy thuật toán phát huy hiệu năng máy tính; (3) sự kết hợp hữu cơ giữa lập luận toán học và công cụ tính toán.
